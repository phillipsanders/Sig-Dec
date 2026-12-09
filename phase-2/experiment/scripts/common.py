"""Shared settings and helpers for preflight.py and run.py."""
import json, os, re, stat
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "config.json").read_text())


def mcp_config_path():
    """Write the Figma-only MCP config, pinned to one server version, to a private file outside the repo.
    No Figma access token (Amendment 5): without it the server's web-API tools (version history, comments,
    file data) cannot reach the file's past versions; building and reading go through the desktop plugin."""
    src = json.loads(Path(os.path.expanduser("~/.claude.json")).read_text())["mcpServers"]["figma-console"]
    env = {k: v for k, v in src.get("env", {}).items() if "TOKEN" not in k.upper()}
    env["FIGMA_ACCESS_TOKEN"] = ""  # also overrides a token inherited from the shell
    cfg = {"mcpServers": {"figma-console": {"type": "stdio", "command": "npx",
                                             "args": ["-y", CONFIG["figma"]["mcp_package"]], "env": env}}}
    root = Path(CONFIG["run_root"]); root.mkdir(parents=True, exist_ok=True)
    p = root / "mcp.json"
    p.write_text(json.dumps(cfg)); p.chmod(stat.S_IRUSR | stat.S_IWUSR)
    return p


DENY_ROOTS = ["//Users/**", "~/**", "//Volumes/**", "//System/Volumes/**", "//private/tmp/claude-501/**", "//tmp/claude-501/**",
              "//private/var/folders/**", "//var/folders/**"]
# instruction files Claude Code would load from a parent folder of a run (Amendment 6): none may exist
INSTRUCTION_FILES = ("CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", ".claude")


def settings_path(repo):
    """Permission rules that keep the agent inside its own run folder (Amendment 6). The file tools are allowed
    only under `repo`; with --permission-mode dontAsk everything not allowed is refused, so the agent cannot
    read or write other run folders, /private/tmp, the home folder (the experiment repository, the proposals,
    credentials), other sessions' scratch space or the runner's files. The deny rules stay as a second line."""
    root = Path(CONFIG["run_root"])
    deny_paths = DENY_ROOTS + [f"/{root}/mcp.json", f"/{root}/settings.json"]
    rules = [f"{tool}({p})" for tool in ("Read", "Edit", "Write", "Glob", "Grep") for p in deny_paths]
    rules += [f"mcp__figma-console__{t}" for t in CONFIG["figma_tools_blocked"]]  # Amendment 5, with --disallowedTools
    p = root / "settings.json"
    # showThinkingSummaries: the log keeps a summary of the agent's reasoning (otherwise its thinking is omitted
    # from the stream). It changes what is recorded, not how the model reasons (Amendment 5).
    # autoMemoryEnabled false: no memory folder is offered to the agent or kept between sessions (Amendment 6).
    p.write_text(json.dumps({"permissions": {"allow": scoped_allow(repo), "deny": rules, "defaultMode": "dontAsk"},
                             "showThinkingSummaries": True, "autoMemoryEnabled": False}, indent=2))
    return p


def scoped_allow(repo):
    """File tools allowed under the run's own folder only (Read rules also cover Glob and Grep; Edit rules cover
    Write and Edit)."""
    r = "/" + str(Path(repo)).rstrip("/") + "/**"
    return [f"{t}({r})" for t in ("Read", "Glob", "Grep", "Edit", "Write")]


FIGMA = "mcp__figma-console__"
AGENT_ENV = dict(os.environ, DISABLE_AUTOUPDATER="1", CLAUDE_CODE_DISABLE_AUTO_MEMORY="1")


def claude_cmd(prompt, mcp, repo, resume=None):
    """Five built-in tools, allowed inside the run folder only, and a named list of Figma tools (Amendment 5):
    the tools that switch on hidden tool sets or call them indirectly, and every history, comment and file-data
    tool, are removed from the agent. Anything that would ask for permission is refused (Amendment 6)."""
    tools = CONFIG["tools"]
    figma = [FIGMA + t for t in CONFIG["figma_tools"]]
    blocked = [FIGMA + t for t in CONFIG["figma_tools_blocked"]]
    cmd = ["claude", "-p", prompt, "--model", CONFIG["model"], "--output-format", "stream-json", "--verbose",
           "--setting-sources", "project", "--settings", str(settings_path(repo)),
           "--strict-mcp-config", "--mcp-config", str(mcp),
           "--permission-mode", "dontAsk", "--permission-prompts", "none",
           "--tools", ",".join(tools), "--allowedTools", ",".join(scoped_allow(repo) + figma),
           "--disallowedTools", ",".join(blocked)]
    if resume:
        cmd += ["--resume", resume]
    return cmd


def instruction_files_above(repo):
    """Instruction files in any parent folder of a run folder, up to /, that Claude Code would load (must be none)."""
    found, d = [], Path(repo).parent
    while True:
        found += [str(d / n) for n in INSTRUCTION_FILES if (d / n).exists()]
        if d.parent == d:
            return found
        d = d.parent


def _inside(p, root):
    p, root = os.path.normpath(p).lower(), os.path.normpath(root).lower()
    return p == root or p.startswith(root + "/")


def file_call_targets(inp, cwd):
    """Every absolute path a file-tool call names: its path, and its pattern or glob when they hold a folder."""
    base = inp.get("file_path") or inp.get("path") or ""
    base = os.path.join(cwd, base) if base and not base.startswith(("/", "~")) else (base or cwd)
    base = os.path.expanduser(base)
    out = [base]
    for k in ("pattern", "glob"):
        pat = str(inp.get(k) or "")
        if inp.get(k) and ("/" in pat or ".." in pat or pat.startswith("~")):
            pat = os.path.expanduser(pat)
            head = pat.split("*")[0].split("{")[0]
            out.append(head if head.startswith("/") else os.path.join(base, head))
    return out


def outside_calls(events, repo):
    """File-tool calls that named a path outside the run folder (resolved, case-insensitive), with whether each
    was refused. A call that was not refused is a breach of isolation (the runner halts)."""
    results, out = {}, []
    for e in events:
        if e.get("type") == "user" and isinstance((e.get("message") or {}).get("content"), list):
            for c in e["message"]["content"]:
                if isinstance(c, dict) and c.get("type") == "tool_result":
                    results[c.get("tool_use_id")] = c
    for e in events:
        if e.get("type") != "assistant":
            continue
        for c in (e.get("message") or {}).get("content", []):
            if c.get("type") == "tool_use" and c.get("name") in CONFIG["tools"]:
                bad = [t for t in file_call_targets(c.get("input", {}), str(repo)) if not _inside(t, str(repo))]
                if bad:
                    r = results.get(c.get("id"), {})
                    txt = r.get("content", "")
                    txt = "".join(x.get("text", "") for x in txt if isinstance(x, dict)) if isinstance(txt, list) else str(txt)
                    refused = bool(r.get("is_error")) or bool(re.search(r"permission|denied|not allowed|blocked", txt[:300], re.I))
                    out.append({"tool": c.get("name"), "targets": bad, "refused": refused})
    return out


def rate_limit(events):
    """Latest usage windows from a stream: {'five_hour': {'utilization', 'resetsAt'}, 'seven_day': {...}}."""
    last = {}
    for e in events:
        if e.get("type") == "rate_limit_event":
            last = e.get("rate_limit_info", {}).get("unifiedWindows", {}) or last
    return last
