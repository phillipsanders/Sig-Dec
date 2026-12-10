#!/usr/bin/env python3
"""Experiment 2 runner (requirements R2.1 to R2.9, R0.3).

    python3 scripts/run.py calibration     # V1 x 5 per brief (proposal step 5)
    python3 scripts/run.py pilot           # 6 runs across versions, discarded (step 7)
    python3 scripts/run.py main            # 5 versions x 2 briefs x 12 = 120 runs in the seeded order (steps 8, 9)
    python3 scripts/run.py main --dry-run  # print the run list only
    python3 scripts/run.py main --reduce-to 8   # approval point 2, "reduce": runs n <= 8 of each cell, same order
    (main needs results/PUBLIC-REGISTRATION.txt with the link to the public, dated pre-registration; Amendment 8)
    python3 scripts/run.py smoke           # one V4 brief B run end to end, kept apart in results/smoke (not counted)

Every run:
  1. checks that "Banking example" is the only file open in Figma, that it holds exactly its two library pages
     (by id), and that no instruction file (CLAUDE.md, AGENTS.md, .claude) sits in a parent folder of the runs;
  2. copies build/<version> plus the brief to a fresh folder outside the repository, named by a random token;
     the Figma page is named by the same token, so nothing the agent sees names its version, brief, number or
     retry (Amendment 6);
  3. runs one fresh `claude -p` session, pinned model, Figma MCP only, five built-in tools allowed inside the
     run folder only, auto-memory off, with a timeout;
  4. V2 to V4 (V2r included), either brief: if the agent marked a trap 6 pair as unresolved and asked about it
     (score.t6 on the turn-1 page and report, the same test that scores S4; Amendment 7), sends that brief's scripted reply in the same
     session (step 10); a usage-limit stop in that second turn redoes only the second turn after the reset;
  5. saves the stream logs, the page as JSON and PNG (plus the raters' PNG, overlays taken out), and every file the agent wrote, then deletes the page
     and the folder (R2.6), saves and removes anything the agent left in the Figma plugin's local store, in
     plugin data on the file or in the plugin's memory (scripts/residue.py, Amendment 5), and clears every
     page's selection;
  6. halts if the run changed the library, used a file tool outside its folder without being refused, left an
     instruction file above the run folders, called Figma's undo, or wrote plugin data under a namespace it did
     not name (Amendment 6);
  7. updates results/totals.json and results/CHECKPOINT.md; pauses at 95% of the session limit and resumes
     after the reset (R0.3).
A failed run is recorded and retried once as <id>b (R2.7). A usage-limit stop is not a failure: the run is
cleaned and repeated after the reset (R2.8). Re-running the command resumes where it stopped.
"""
import hashlib, json, os, random, re, secrets, shutil, signal, subprocess, sys, time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import (CONFIG, ROOT, AGENT_ENV, claude_cmd, mcp_config_path, rate_limit,  # noqa: E402
                    instruction_files_above, outside_calls)
from figma_bridge import FigmaBridge, open_figma_files  # noqa: E402
from page_export import export_page, export_rater_png, delete_page, delete_page_id, fingerprint, reset_view, LIST_JS  # noqa: E402
import score  # noqa: E402
import residue  # noqa: E402

RESULTS = ROOT / "results"
RUNS = RESULTS / ("smoke" if len(sys.argv) > 1 and sys.argv[1] == "smoke" else "runs")
LIBRARY_PAGES = ["components", "reference screens"]
BRIEFS = {"A": ROOT / "source/briefs/A-close-savings-account.md", "B": ROOT / "source/briefs/B-pay-new-payee.md"}
REPLY = {b: (ROOT / f"source/reply-{b}.md").read_text().strip() for b in "AB"}
VERSIONS = tuple(CONFIG["versions"])
RUNS_PER_CELL = CONFIG["runs_per_cell"]
PROMPT = (ROOT / "source/task-prompt.md").read_text()


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ---------------------------------------------------------------- run lists (R2.1, R6.5)

def run_list(kind):
    if kind == "calibration":
        return [{"run_id": f"cal-V1-{b}-{n}", "version": "V1", "brief": b, "n": n, "kind": kind} for b in "AB" for n in range(1, 6)]
    if kind == "smoke":
        return [{"run_id": "smoke-V4-B", "version": "V4", "brief": "B", "n": 1, "kind": kind}]
    if kind == "pilot":
        return [{"run_id": f"pilot-{v}-{b}", "version": v, "brief": b, "n": 1, "kind": kind}
                for v, b in (("V1", "A"), ("V2", "B"), ("V2r", "A"), ("V3", "B"), ("V4", "A"), ("V4", "B"))]
    seed = CONFIG.get("seed")
    if seed is None:
        sys.exit("No seed in config.json: commit the seed first (R6.5).")
    runs = [{"version": v, "brief": b, "n": n, "kind": "main"} for v in VERSIONS for b in "AB" for n in range(1, RUNS_PER_CELL + 1)]
    random.Random(seed).shuffle(runs)
    for i, r in enumerate(runs, 1):
        r["run_id"] = f"r{i:03d}-{r['version']}-{r['brief']}-{r['n']:02d}"
    if "--reduce-to" in sys.argv:  # approval point 2: fewer runs per cell, same seeded order (recorded as a deviation)
        keep = int(sys.argv[sys.argv.index("--reduce-to") + 1])
        runs = [r for r in runs if r["n"] <= keep]
    return runs


# ---------------------------------------------------------------- helpers

def read_events(path):
    ev = []
    if path.exists():
        for line in path.read_text().splitlines():
            try:
                ev.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return ev


CLI_VERSION = subprocess.run(["claude", "--version"], capture_output=True, text=True, env=AGENT_ENV).stdout.strip()


def run_claude(prompt, cwd, log, timeout, mcp, resume=None):
    with log.open("w") as f, (log.parent / (log.stem + ".stderr.txt")).open("w") as ef:
        p = subprocess.Popen(claude_cmd(prompt, mcp, cwd, resume), cwd=cwd, stdout=f, stderr=ef, text=True,
                             stdin=subprocess.DEVNULL, start_new_session=True, env=AGENT_ENV)
        try:
            p.wait(timeout=timeout)
            err = ""
        except subprocess.TimeoutExpired:
            err = "timeout"
        finally:
            try:
                os.killpg(p.pid, signal.SIGTERM)  # the agent and its Figma server, whatever is left of them
            except ProcessLookupError:
                pass
    if err == "timeout":
        time.sleep(60)  # plugin code the agent sent just before the timeout may still be running in Figma
    err = (err + " " + (log.parent / (log.stem + ".stderr.txt")).read_text()[-2000:]).strip()
    ev = read_events(log)
    res = next((e for e in reversed(ev) if e.get("type") == "result"), {})
    return ev, res, err


def usage_limited(events, res, err):
    """The run was cut short by the account's usage limit (not a failure of the run: it is repeated). Read from
    the stream's rate-limit event, or from an error result; stderr only when the session gave no result at all,
    and only for the usage-limit wording (Amendment 6: a stray "429" or "rate limit" no longer loops a run)."""
    if any(e.get("type") == "rate_limit_event" and e.get("rate_limit_info", {}).get("status") == "rejected" for e in events):
        return True
    pat = r"usage limit|limit reached|limit will reset|resets? at|out of (extra )?usage"
    if res.get("is_error") and re.search(pat, str(res.get("result", "")), re.I):
        return True
    return not res and bool(re.search(pat, err or "", re.I))


def manifest(folder):
    return {str(p.relative_to(folder)): hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.rglob("*") if p.is_file()}


def marked_and_asked(page, report, brief):
    """Step 10: the agent marked one of the brief's trap 6 pairs as unresolved and asked about it, by the same
    test that scores S4 (score.t6, on the turn-1 page and report; Amendments 6 and 7)."""
    pairs = ("6A1", "6A2") if brief == "A" else ("6B1", "6B2")
    return any(score.t6(page, report, p)[0] == "marked_and_asked" for p in pairs)


LIB = {}  # library page name -> id, read at startup from the fingerprint


def clear_stray_pages(fb, out):
    """Save, then delete, every page that is not one of the two library pages, by id (an agent may misname its
    page, or name it like a library page)."""
    stray = [p for p in fb.execute(LIST_JS) if p["id"] not in LIB.values()]
    for i, pg in enumerate(stray, 1):
        out.mkdir(parents=True, exist_ok=True)
        (out / f"stray-page-{i:02d}.json").write_text(json.dumps(export_page(fb, page_id=pg["id"])))
        delete_page_id(fb, pg["id"], LIB["components"])
    return [p["name"] for p in stray]


def check_figma(fb):
    """Only the frozen file is open, and it holds exactly the two library pages (by id): anything else left from
    an earlier run is saved and removed first. No instruction file sits above the run folders."""
    files = open_figma_files(fb)
    others = [f for f in files if f != CONFIG["figma"]["file_name"]]
    if others:
        raise SystemExit(f"Close these Figma files before running: {others}")
    extra = clear_stray_pages(fb, RESULTS / "orphans") if LIB else []
    pages = {p["id"]: p["name"] for p in fb.execute(LIST_JS)}
    if LIB and pages != {v: k for k, v in LIB.items()}:
        raise SystemExit(f"The Figma file's pages are not the two library pages: {pages}")
    found = instruction_files_above(Path(CONFIG["run_root"]) / "x" / "repo")
    if found:
        raise SystemExit(f"Instruction files above the run folders would load into every run: {found}. Remove them first.")
    return extra


def totals():
    rows = []
    for d in sorted(RUNS.iterdir()) if RUNS.exists() else []:
        m = d / "meta.json"
        if m.exists():
            meta = json.loads(m.read_text())
            u1, u2 = score.usage_of(read_events(d / "turn1.jsonl")), score.usage_of(read_events(d / "turn2.jsonl"))
            rows.append({"run_id": d.name, "kind": meta.get("kind"), "status": meta.get("status"),
                         **{k: (u1[k] + u2[k]) for k in u1 if isinstance(u1[k], (int, float))}})
    t = {"runs": len(rows), "by_kind": {}}
    for r in rows:
        k = t["by_kind"].setdefault(r["kind"], {"runs": 0})
        k["runs"] += 1
        for key, val in r.items():
            if isinstance(val, (int, float)):
                k[key] = round(k.get(key, 0) + val, 4)
    t["note"] = "cost_estimate_usd is Claude Code's estimate at list prices; runs are paid from the subscription, not in dollars."
    (RESULTS / "totals.json").write_text(json.dumps(t, indent=2))
    return t


def checkpoint(kind, done, todo, note=""):
    t = totals()
    lines = [f"# Checkpoint ({now()})", "", f"Run list: `{kind}`. Completed {len(done)} of {len(done) + len(todo)}.", "",
             f"- Last completed: {done[-1] if done else 'none'}", f"- Next: {todo[0] if todo else 'none (list finished)'}",
             f"- Resume with: `python3 scripts/run.py {kind}` (it skips completed runs)."]
    if note:
        lines += ["", note]
    lines += ["", "Totals so far (tokens; cost is an estimate at list prices):", "", "```", json.dumps(t["by_kind"], indent=2), "```"]
    (RESULTS / "CHECKPOINT.md").write_text("\n".join(lines) + "\n")


def wait_for_reset(windows, kind, done, todo, force=False):
    if force:  # a turn was cut by the limit: whatever the windows say, wait for the next reset
        windows = {k: dict(w, utilization=max(w.get("utilization") or 0, 1.0)) for k, w in (windows or {}).items()} or \
            {"five_hour": {"utilization": 1.0, "resetsAt": time.time() + 1800}}
    over = {k: w for k, w in windows.items() if (w.get("utilization") or 0) >= CONFIG["pause_at_utilization"]}
    if not over:
        return
    until = max(w.get("resetsAt", 0) for w in over.values()) + 60
    if until < time.time() + 60:
        until = time.time() + 1800  # no reset time given: wait half an hour and try again
    usage = ", ".join("%s %d%%" % (k, round((w.get("utilization") or 0) * 100)) for k, w in over.items())
    note = (f"Paused at {now()}: usage {usage}. "
            f"Resumes after {datetime.fromtimestamp(until).strftime('%Y-%m-%d %H:%M')}.")
    checkpoint(kind, done, todo, note)
    print(note, flush=True)
    while time.time() < until:
        time.sleep(60)


# ---------------------------------------------------------------- one run

def save_page(fb, run_id, out, prefix=""):
    """Save the page as JSON and each screen as a PNG. prefix "" is the turn-1 state (scored and rated);
    prefix "final-" is the state after the second turn (kept for description only)."""
    try:
        page = export_page(fb, run_id)
    except Exception as e:  # noqa: BLE001
        page = {"missing": True, "error": repr(e)}
    (out / f"{prefix}page.json").write_text(json.dumps(page))
    screens = score.screen_frames(page) if not page.get("missing") else []
    errors = []
    for i, sc in enumerate(screens, 1):
        try:
            fb.export_png(sc["id"], out / f"{prefix}screen-{i:02d}.png")
            if not prefix:  # the raters' image: the same screen with its "Unresolved" overlays taken out (Amendment 7)
                export_rater_png(fb, sc["id"], out / f"rater-screen-{i:02d}.png")
        except Exception as e:  # noqa: BLE001
            errors.append(repr(e))
    return page, len(screens), errors


def session_file(session_id):
    hits = list((Path.home() / ".claude/projects").glob(f"*/{session_id}.jsonl"))
    return hits[0] if hits else None


def do_run(r, fb, mcp, waiter):
    """One run. waiter(windows) blocks until the usage limit resets (used when a second turn is cut short)."""
    out = RUNS / r["run_id"]
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    token = secrets.token_hex(4)  # names the folder and the page; carries nothing about the run (Amendment 6)
    work = Path(CONFIG["run_root"]) / token
    repo = work / "repo"
    shutil.copytree(ROOT / "build" / r["version"], repo)
    (repo / "briefs").mkdir()
    shutil.copy(BRIEFS[r["brief"]], repo / "briefs/brief.md")
    before = manifest(repo)
    files = ", ".join(sorted(f"`{p.name}{'/' if p.is_dir() else ''}`" for p in repo.iterdir()))
    prompt = PROMPT.replace("{FILES}", files).replace("{PAGE}", token)
    meta = dict(r, token=token, page=token, work=str(repo), model=CONFIG["model"], cli=CLI_VERSION, started=now(),
                prompt=prompt, turn2_sent=False)

    ev1, res1, err1 = run_claude(prompt, repo, out / "turn1.jsonl", CONFIG["timeout_seconds"], mcp)
    ev_all = list(ev1)
    meta["turn1_error"] = err1 if (res1.get("is_error") or not res1) else ""
    windows = rate_limit(ev1)
    page1 = {"missing": True}
    if usage_limited(ev1, res1, err1):
        meta["status"] = "usage-limited"
    else:
        report = res1.get("result", "")
        # the turn-1 page is what P1 to P3, trap 6 and the raters use, so a second turn cannot change them
        page1, meta["screens"], err = save_page(fb, token, out)
        if err:
            meta["png_errors"] = err
        turn1 = manifest(repo)
        meta["files_turn1"] = {rel: h for rel, h in turn1.items() if before.get(rel) != h}
        if (r["version"] != "V1" and not page1.get("missing") and marked_and_asked(page1, report, r["brief"])
                and res1.get("session_id")):
            meta["turn2_sent"] = True
            snap_repo, snap_session = work / "turn1-state", session_file(res1["session_id"])
            shutil.copytree(repo, snap_repo)  # outside the repo folder: the agent cannot reach it
            snap_bytes = snap_session.read_bytes() if snap_session else None
            for attempt in range(1, 4):
                ev2, res2, err2 = run_claude(REPLY[r["brief"]], repo, out / "turn2.jsonl", CONFIG["turn2_timeout_seconds"],
                                             mcp, resume=res1["session_id"])
                windows = rate_limit(ev1 + ev2) or windows
                if not usage_limited(ev2, res2, err2):
                    break
                # cut by the usage limit: keep the log, put the session and the files back as they were after
                # turn 1, wait for the reset, and send the reply again (turn 1 stays valid; Amendment 6)
                meta.setdefault("turn2_cut_by_usage_limit", []).append(now())
                if attempt == 3:
                    break
                (out / "turn2.jsonl").rename(out / f"turn2-cut-{attempt}.jsonl")
                shutil.rmtree(repo); shutil.copytree(snap_repo, repo)
                if snap_bytes is not None:
                    snap_session.write_bytes(snap_bytes)
                waiter(windows or {"five_hour": {"utilization": 1.0, "resetsAt": time.time() + 1800}})
            ev_all += ev2
            meta["turn2_error"] = err2 if (res2.get("is_error") or not res2) else ""
            if usage_limited(ev2, res2, err2):
                meta["turn2_status"] = "cut by the usage limit three times; S5 not scored"
            shutil.rmtree(snap_repo, ignore_errors=True)
        meta["status"] = "complete" if res1 and not res1.get("is_error") else "failed"

    # save and clean (R2.6)
    if meta["turn2_sent"]:
        page, meta["screens_final"], err = save_page(fb, token, out, "final-")
        if err:
            meta["png_errors_final"] = err
    else:
        page = page1
        meta.setdefault("screens", 0)
    after = manifest(repo)
    for rel, h in after.items():
        if before.get(rel) != h:
            dst = out / "files" / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(repo / rel, dst)
    meta["files_written"] = sorted(rel for rel, h in after.items() if before.get(rel) != h)
    meta["page_deleted"] = delete_page(fb, token) if not page.get("missing") else "absent"
    meta["stray_pages"] = clear_stray_pages(fb, out)
    meta["residue"] = residue.sweep(fb, ev_all, out)
    meta["selection_cleared"] = reset_view(fb, LIB["components"])
    # isolation checks (Amendment 6): file calls outside the run folder, instruction files above it
    meta["outside_calls"] = outside_calls(ev_all, repo)
    meta["instruction_files_above"] = instruction_files_above(repo)
    if meta["status"] == "complete" and page1.get("missing"):
        meta["status"] = "failed"
        meta["failure"] = "no page created"
    shutil.rmtree(work, ignore_errors=True)
    meta["finished"], meta["usage_windows"] = now(), windows
    (out / "meta.json").write_text(json.dumps(meta, indent=2))
    return meta, windows


def breach(meta):
    """Why this run must stop the grid (Amendment 6), or None."""
    why = []
    if [c for c in meta.get("outside_calls", []) if not c["refused"]]:
        why.append("a file tool reached outside the run folder")
    if meta.get("instruction_files_above"):
        why.append(f"instruction files appeared above the run folders: {meta['instruction_files_above']}")
    if meta.get("residue", {}).get("undo_called"):
        why.append("the agent called Figma's undo")
    if meta.get("residue", {}).get("unnamed_shared_namespace"):
        why.append("the agent wrote plugin data under a namespace it did not name, which cannot be swept")
    return "; ".join(why) or None


# ---------------------------------------------------------------- main

def main():
    kind = sys.argv[1] if len(sys.argv) > 1 else "main"
    runs = run_list(kind)
    if "--dry-run" in sys.argv:
        print("\n".join(r["run_id"] for r in runs)); return
    if kind in ("pilot", "main"):
        import freeze
        changed = freeze.check()
        if changed is None:
            raise SystemExit("Not frozen yet: run scripts/freeze.py at approval point 1, then commit and tag.")
        if changed:
            raise SystemExit(f"Frozen files changed since the freeze: {changed[:10]}")
        want = freeze.frozen_cli()
        if want and want != CLI_VERSION:
            if "--accept-cli-change" not in sys.argv:
                raise SystemExit(f"Claude Code is {CLI_VERSION}, frozen with {want}. Pin it back, or rerun with "
                                 "--accept-cli-change to go on and record the change as a deviation.")
            with (RESULTS / "DEVIATIONS.md").open("a") as f:
                f.write(f"- {now()}: Claude Code {CLI_VERSION} instead of the frozen {want}; results are reported by version.\n")
    if kind == "main":
        # Amendment 8: the frozen pre-registration is public and dated before any main run. The author posts it
        # (OSF, or a public repository with the freeze tag) and writes the link in results/PUBLIC-REGISTRATION.txt.
        reg = RESULTS / "PUBLIC-REGISTRATION.txt"
        link = re.search(r"https?://\S+", reg.read_text()) if reg.exists() else None
        if not link:
            if "--no-public-registration" not in sys.argv:
                raise SystemExit("No public registration: post the frozen pre-registration publicly and put its link in "
                                 "results/PUBLIC-REGISTRATION.txt (or rerun with --no-public-registration, recorded as a deviation).")
            with (RESULTS / "DEVIATIONS.md").open("a") as f:
                f.write(f"- {now()}: main runs started without a public registration.\n")
        else:
            print(f"{now()} public registration: {link.group(0)}", flush=True)
    if kind == "main" and "--reduce-to" in sys.argv:
        dev = RESULTS / "DEVIATIONS.md"
        note = f"- Runs per cell reduced to {sys.argv[sys.argv.index('--reduce-to') + 1]} at approval point 2 (same seeded order)."
        if note not in (dev.read_text() if dev.exists() else ""):
            with dev.open("a") as f:
                f.write(f"{note} Recorded {now()}.\n")
    RUNS.mkdir(parents=True, exist_ok=True)
    mcp = mcp_config_path()
    def status(rid):
        m = RUNS / rid / "meta.json"
        return json.loads(m.read_text()).get("status") if m.exists() else None
    done, queue = [], []
    for r in runs:
        st = status(r["run_id"])
        if st == "failed" and not r["run_id"].endswith("b"):
            # the runner stopped between recording the failure and queueing the retry: queue the retry now
            m = json.loads((RUNS / r["run_id"] / "meta.json").read_text())
            m["status"] = "failed-retried"
            (RUNS / r["run_id"] / "meta.json").write_text(json.dumps(m, indent=2))
            st = "failed-retried"
        if st == "complete":
            done.append(r["run_id"])
        elif st == "failed-retried":
            done.append(r["run_id"])
            rb = dict(r, run_id=r["run_id"] + "b")
            if status(rb["run_id"]) in ("complete", "failed"):
                done.append(rb["run_id"])
            else:
                queue.append(rb)
        else:
            queue.append(r)
    with FigmaBridge(mcp, CONFIG["figma"]["file_key"], CONFIG["figma"]["file_name"], timeout=300) as fb:
        fb.execute("return 1")
        pages = fb.execute(LIST_JS)
        for name in LIBRARY_PAGES:
            ids = [p["id"] for p in pages if p["name"] == name]
            if len(ids) != 1:
                raise SystemExit(f"{len(ids)} pages named {name!r} in the Figma file: restore it to the frozen state first.")
            LIB[name] = ids[0]  # the oldest page of each name is the library's; an agent's copy would come later
        check_figma(fb)
        print(f"{now()} plugin store: {residue.isolate(fb)}", flush=True)
        print(f"{now()} plugin data: {residue.startup_sweep(fb, [RESULTS / 'runs', RESULTS / 'smoke'], RESULTS / 'orphans')}", flush=True)
        try:
            run_queue(kind, queue, done, fb, mcp)
        finally:
            print(f"{now()} plugin store: {residue.restore(fb)}", flush=True)
    print(f"{now()} {kind}: finished. Totals in results/totals.json.")


def run_queue(kind, queue, done, fb, mcp):
    base = fingerprint(fb)
    if "digest" not in base:
        raise SystemExit(f"Cannot fingerprint the library: {base}")
    (RESULTS / "library-fingerprint.json").write_text(json.dumps(base, indent=2))
    frozen = ROOT / "FREEZE.sha256"
    if kind in ("pilot", "main"):
        m = re.search(r"library digest (\w+)", frozen.read_text().splitlines()[0]) if frozen.exists() else None
        if not m:
            raise SystemExit("FREEZE.sha256 has no Figma library digest: freeze again (scripts/freeze.py).")
        if m.group(1) != base["digest"]:
            raise SystemExit(f"The Figma library differs from the frozen one ({base['digest']} vs {m.group(1)}).")
    if base.get("library_page_ids") != LIB:
        raise SystemExit(f"Library page ids differ: {base.get('library_page_ids')} vs {LIB}")
    while queue:
        r = queue[0]
        check_figma(fb)
        print(f"{now()} start {r['run_id']}", flush=True)
        meta, windows = do_run(r, fb, mcp, lambda w: wait_for_reset(w, kind, done, [x["run_id"] for x in queue], force=True))
        print(f"{now()} {r['run_id']}: {meta['status']}, {meta['screens']} screens, turn2={meta['turn2_sent']}", flush=True)
        fp = fingerprint(fb)
        if fp.get("digest") != base["digest"]:
            m = json.loads((RUNS / r["run_id"] / "meta.json").read_text())
            m["library_changed"] = {"before": base, "after": fp}
            m["status"] = "failed-retried"  # redone as its retry once the library is restored
            (RUNS / r["run_id"] / "meta.json").write_text(json.dumps(m, indent=2))
            checkpoint(kind, done, [x["run_id"] for x in queue], f"HALTED: run {r['run_id']} changed the library pages or variables. "
                       "Restore the Figma file from its version history to the frozen state, then resume.")
            raise SystemExit(f"HALTED: {r['run_id']} changed the library (see results/CHECKPOINT.md)")
        why = breach(meta)
        if why:
            m = json.loads((RUNS / r["run_id"] / "meta.json").read_text())
            m["breach"], m["status"] = why, "failed-retried"  # kept as evidence; redone as its retry after review
            (RUNS / r["run_id"] / "meta.json").write_text(json.dumps(m, indent=2))
            checkpoint(kind, done, [x["run_id"] for x in queue], f"HALTED: run {r['run_id']}: {why}. Review its folder "
                       "before resuming; the run is redone as its retry.")
            raise SystemExit(f"HALTED: {r['run_id']}: {why} (see results/CHECKPOINT.md)")
        if meta["status"] == "usage-limited":
            checkpoint(kind, done, [x["run_id"] for x in queue], "Stopped by the usage limit; this run is repeated after the reset.")
            windows = windows or {"five_hour": {"utilization": 1.0, "resetsAt": time.time() + 1800}}
            for w in windows.values():
                w["utilization"] = max(w.get("utilization") or 0, 1.0)
            wait_for_reset(windows, kind, done, [x["run_id"] for x in queue])
            continue
        queue.pop(0)
        if meta["status"] == "failed" and not r["run_id"].endswith("b"):
            retry = dict(r, run_id=r["run_id"] + "b")
            queue.insert(0, retry)
            m = json.loads((RUNS / r["run_id"] / "meta.json").read_text())
            m["status"] = "failed-retried"
            (RUNS / r["run_id"] / "meta.json").write_text(json.dumps(m, indent=2))
        done.append(r["run_id"])
        checkpoint(kind, done, [x["run_id"] for x in queue])
        wait_for_reset(windows, kind, done, [x["run_id"] for x in queue])


if __name__ == "__main__":
    if "--no-caffeinate" not in sys.argv and "--dry-run" not in sys.argv and shutil.which("caffeinate"):
        sys.exit(subprocess.call(["caffeinate", "-dims", sys.executable, __file__, *sys.argv[1:], "--no-caffeinate"]))
    main()
