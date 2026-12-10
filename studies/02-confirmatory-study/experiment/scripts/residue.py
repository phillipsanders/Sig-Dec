"""Close the channels through which one run could leave something for a later run (Amendment 5).

Deleting a run's page removes everything on it, but three stores outlive the page:
  - the Figma plugin's local store (figma.clientStorage), shared by every file and every session on this Mac;
  - plugin data written on the document or on library nodes (setPluginData, setSharedPluginData);
  - the plugin's memory (globalThis), which agents use to keep helper code between calls. A new agent's
    session was not seen to inherit it (tested), but the runner's session can see it, so it is cleared too.

The runner calls these helpers:
  - isolate(fb):      before the first run, back up the plugin's local store to a private folder outside the
                      repository (agents are denied the home folder), check the backup, then empty the store;
                      after a crash, refuse to go on while the plugin's memory holds names a run left (Amendment 6);
  - startup_sweep:    before the first run, save and remove plugin data a crashed run may have left (Amendment 6);
  - sweep(fb, ev, d): after every run, save to the run folder and remove whatever the agent left in any of them,
                      and put back the bridge plugin's own setting if a run changed it (Amendment 6);
  - restore(fb):      when the runner exits, put the backed-up entries back.

    python3 scripts/residue.py status            # what the stores hold now
    python3 scripts/residue.py restore           # put back the latest backup by hand (after a crash)
"""
import base64, hashlib, json, re, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import CONFIG  # noqa: E402

PRIVATE = Path.home() / ".sigdec-exp2-private"   # outside the repository and outside the agents' reach
PENDING = PRIVATE / "PENDING-RESTORE"            # names the backup still to be restored
CLEAN_GLOBALS = PRIVATE / "clean-globals.json"   # the plugin's memory before any run (names only)
KEEP = {"cloudConfig"}                           # the bridge plugin's own setting: never touched
CHUNK = 400_000

KEYS_JS = "return (await figma.clientStorage.keysAsync()).filter(k => !%s.includes(k));" % json.dumps(sorted(KEEP))


def _get_js(key, offset):
    return (f"const v = await figma.clientStorage.getAsync({json.dumps(key)});"
            "const isBytes = v instanceof Uint8Array;"
            "const s = isBytes ? figma.base64Encode(v) : JSON.stringify(v === undefined ? null : v);"
            f"return {{bytes: isBytes, total: s.length, part: s.slice({offset}, {offset + CHUNK})}};")


def read_key(fb, key):
    parts, off = [], 0
    while True:
        r = fb.execute(_get_js(key, off), timeout_ms=120000)
        parts.append(r["part"])
        off += CHUNK
        if off >= r["total"]:
            return {"bytes": r["bytes"], "data": "".join(parts)}


def write_key(fb, key, entry):
    """Write one entry back. A large value is sent in chunks into the plugin's memory (not its store, which has
    a 5 MB quota), then stored once."""
    s = entry["data"]
    fb.execute("globalThis.__sigdec_restore = ''; return 1")
    for i in range(0, max(len(s), 1), CHUNK):
        fb.execute(f"globalThis.__sigdec_restore += {json.dumps(s[i:i + CHUNK])}; return 1")
    decode = "figma.base64Decode(s)" if entry["bytes"] else "JSON.parse(s)"
    fb.execute(f"const s = globalThis.__sigdec_restore; delete globalThis.__sigdec_restore;"
               f"await figma.clientStorage.setAsync({json.dumps(key)}, {decode}); return 1", timeout_ms=120000)


def snapshot(fb):
    return {k: read_key(fb, k) for k in fb.execute(KEYS_JS)}


def digest(snap):
    return hashlib.sha256(json.dumps(snap, sort_keys=True).encode()).hexdigest()


def clear(fb, keys):
    for k in keys:
        fb.execute(f"await figma.clientStorage.deleteAsync({json.dumps(k)}); return 1")


def isolate(fb):
    """Back up and empty the plugin's local store. Returns a short note for the log (key count only)."""
    PRIVATE.mkdir(mode=0o700, exist_ok=True)
    if PENDING.exists():
        # an earlier runner did not restore (crash or kill): keep that backup, and treat what is in the store
        # now as left by a run, so it is not mistaken for the author's own entries. Names a run left in the
        # plugin's memory cannot be told from the plugin's own unless a clean list was kept: halt until the
        # bridge plugin is reopened, which empties its memory.
        if CLEAN_GLOBALS.exists():
            extra = sorted(set(fb.execute(GLOBALS_JS)) - set(json.loads(CLEAN_GLOBALS.read_text())))
            if extra:
                raise SystemExit("The Figma bridge plugin's memory still holds names from an interrupted run "
                                 f"({extra[:8]}). Close and reopen the Desktop Bridge plugin in Figma, then start again.")
        left = snapshot(fb)
        if left:
            orphan = PRIVATE / f"orphan-storage-{time.strftime('%Y%m%d-%H%M%S')}.json"
            orphan.write_text(json.dumps(left)); orphan.chmod(0o600)
            clear(fb, left)
        baseline(fb)
        return f"store already isolated (backup {PENDING.read_text().strip() or 'none: it was empty'}); {len(left)} leftover entries removed"
    CLEAN_GLOBALS.write_text(json.dumps(sorted(fb.execute(GLOBALS_JS)))); CLEAN_GLOBALS.chmod(0o600)
    snap = snapshot(fb)
    if not snap:
        PENDING.write_text("")  # nothing to put back, but a crash from here on is still detected
        baseline(fb)
        return "store empty: nothing to back up"
    f = PRIVATE / f"client-storage-{time.strftime('%Y%m%d-%H%M%S')}.json"
    f.write_text(json.dumps(snap)); f.chmod(0o600)
    if digest(json.loads(f.read_text())) != digest(snapshot(fb)):
        raise SystemExit("The plugin store backup does not match the store: nothing was removed.")
    PENDING.write_text(str(f))
    clear(fb, snap)
    if fb.execute(KEYS_JS):
        raise SystemExit("The plugin store could not be emptied.")
    baseline(fb)
    return f"{len(snap)} entries backed up and removed for the runs"


def restore(fb):
    """Put the pending backup back. Entries a run left behind are removed first (sweep saves them)."""
    if not PENDING.exists():
        return "nothing to restore"
    if not PENDING.read_text().strip():
        clear(fb, fb.execute(KEYS_JS))
        PENDING.unlink()
        return "store left empty, as it was before the runs"
    f = Path(PENDING.read_text().strip())
    snap = json.loads(f.read_text())
    clear(fb, fb.execute(KEYS_JS))
    for k, entry in snap.items():
        write_key(fb, k, entry)
    if digest(snapshot(fb)) != digest(snap):
        raise SystemExit(f"Restore incomplete: the backup is kept at {f}; run `python3 scripts/residue.py restore` again.")
    PENDING.unlink()
    return f"{len(snap)} entries restored from {f.name}"


GLOBALS_JS = "return Object.getOwnPropertyNames(globalThis);"
BASE_GLOBALS, BASE_KEYS, BASE_KEEP = set(), set(), {}


def baseline(fb):
    """Record what the plugin's memory and store hold before a run; sweep() removes only what is added after,
    and puts back the bridge plugin's own setting (KEEP) if a run changed it."""
    BASE_GLOBALS.clear(); BASE_GLOBALS.update(fb.execute(GLOBALS_JS))
    BASE_KEYS.clear(); BASE_KEYS.update(fb.execute(KEYS_JS))
    BASE_KEEP.clear(); BASE_KEEP.update({k: read_key(fb, k) for k in KEEP})
    return len(BASE_GLOBALS), len(BASE_KEYS)


def clear_globals(fb):
    """Delete every name an agent added to the plugin's memory since the baseline; return the names and types."""
    js = ("const base = new Set(%s), out = {};"
          "for (const k of Object.getOwnPropertyNames(globalThis)) if (!base.has(k)) {"
          "  out[k] = typeof globalThis[k]; try { delete globalThis[k]; } catch (e) {} if (k in globalThis) globalThis[k] = undefined; }"
          "return out;") % json.dumps(sorted(BASE_GLOBALS))
    return fb.execute(js) if BASE_GLOBALS else {}


NS_RE = re.compile(r"setSharedPluginData\s*\(\s*(['\"`])([^'\"`]+)\1")
VALID_NS = re.compile(r".{3,}", re.S)


def tool_code(events):
    """Every tool input the agent sent, as text."""
    out = []
    for e in events:
        for c in (e.get("message", {}) or {}).get("content", []) if isinstance(e.get("message"), dict) else []:
            if isinstance(c, dict) and c.get("type") == "tool_use":
                out.append(json.dumps(c.get("input", {})))
    return "\n".join(out)


def namespaces(events):
    """Namespaces the agent wrote shared plugin data under, and whether it wrote any it did not name literally."""
    code = tool_code(events).replace('\\"', '"').replace("\\'", "'")
    found = sorted({m.group(2) for m in NS_RE.finditer(code)})
    unnamed = code.count("setSharedPluginData") > len(NS_RE.findall(code))
    # Figma refuses a namespace shorter than 3 characters, so nothing can be stored under one, and asking Figma
    # about it throws (deviation 1, 10 December 2026: run r004 tried 'sd' before 'sdx', and the sweep stopped on it)
    return [n for n in found if VALID_NS.fullmatch(n)], unnamed


PLUGIN_DATA_JS = r"""
const ns = __NS__, clear = __CLEAR__, found = [];
for (const p of figma.root.children) await p.loadAsync();
const nodes = [figma.root];
for (const p of figma.root.children) nodes.push(p, ...p.findAll(() => true));
for (const n of nodes) {
  for (const k of n.getPluginDataKeys()) { found.push({node: n.id, key: k, value: n.getPluginData(k)}); if (clear) n.setPluginData(k, ''); }
  for (const s of ns) {
    // a namespace Figma refuses to read was refused for writing too, so it holds nothing (deviation 1)
    let keys; try { keys = n.getSharedPluginDataKeys(s); } catch (e) { continue; }
    for (const k of keys) { found.push({node: n.id, namespace: s, key: k, value: n.getSharedPluginData(s, k)}); if (clear) n.setSharedPluginData(s, k, ''); }
  }
}
return found;
"""


def plugin_data(fb, ns=(), clear_it=False):
    js = PLUGIN_DATA_JS.replace("__NS__", json.dumps(list(ns))).replace("__CLEAR__", "true" if clear_it else "false")
    return fb.execute(js, timeout_ms=240000)


def sweep(fb, events, out):
    """After a run: save, then remove, what the agent left in the plugin store or in plugin data on the file."""
    if not BASE_GLOBALS:
        raise RuntimeError("residue.sweep needs residue.baseline (or isolate) first")
    ns, unnamed = namespaces(events)
    left_store = {k: read_key(fb, k) for k in fb.execute(KEYS_JS) if k not in BASE_KEYS}
    left_data = plugin_data(fb, ns, clear_it=True)
    left_globals = clear_globals(fb)
    if left_store:
        clear(fb, left_store)
    changed_keep = {}
    for k, before in BASE_KEEP.items():
        now = read_key(fb, k)
        if now != before:
            changed_keep[k] = now
            if before["data"] == "null" and not before["bytes"]:
                clear(fb, [k])
            else:
                write_key(fb, k, before)
    if left_store or left_data or left_globals or changed_keep:
        (out / "residue.json").write_text(json.dumps({"client_storage": left_store, "plugin_data": left_data,
                                                      "plugin_memory": left_globals, "bridge_setting_changed": changed_keep}))
    return {"client_storage_keys": sorted(left_store), "plugin_data_entries": len(left_data),
            "plugin_memory_names": sorted(left_globals), "shared_namespaces": ns, "unnamed_shared_namespace": unnamed,
            "bridge_setting_restored": sorted(changed_keep), "undo_called": undo_called(events)}


UNDO_RE = re.compile(r"\btriggerUndo\b|\bcommitUndo\b")


def undo_called(events):
    """The agent called Figma's undo from plugin code, which could bring back what the runner deleted (the runner halts)."""
    return bool(UNDO_RE.search(tool_code(events)))


def startup_sweep(fb, log_dirs, out_dir):
    """Before the first run: save and remove plugin data a crashed run may have left on the file, under the
    bridge plugin's own keys or under any shared namespace a past run's log names (Amendment 6)."""
    ns = set()
    for d in log_dirs:
        for log in Path(d).glob("*/turn*.jsonl") if Path(d).exists() else []:
            evs = []
            for line in log.read_text().splitlines():
                try:
                    evs.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
            ns.update(namespaces(evs)[0])
    left = plugin_data(fb, sorted(ns), clear_it=True)
    if left:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        f = Path(out_dir) / f"plugin-data-{time.strftime('%Y%m%d-%H%M%S')}.json"
        f.write_text(json.dumps(left))
    return f"{len(left)} plugin data entries left on the file removed ({len(ns)} namespaces checked)"


def main():
    from common import mcp_config_path
    from figma_bridge import FigmaBridge
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    with FigmaBridge(mcp_config_path(), CONFIG["figma"]["file_key"], CONFIG["figma"]["file_name"], timeout=300) as fb:
        fb.execute("return 1")
        if cmd == "restore":
            print(restore(fb))
        else:
            keys = fb.execute(KEYS_JS)
            print(json.dumps({"plugin_store_entries": len(keys), "plugin_data_entries": len(plugin_data(fb)),
                              "pending_restore": PENDING.read_text().strip() if PENDING.exists() else None}, indent=2))


if __name__ == "__main__":
    main()
