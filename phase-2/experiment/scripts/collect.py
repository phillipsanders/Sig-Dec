#!/usr/bin/env python3
"""R2.10: what each run cost and what the agent did, read from the saved logs (never from the model).

    python3 scripts/collect.py           # the runs in results/runs
    python3 scripts/collect.py --smoke   # the smoke run (results/smoke-usage.csv, results/smoke-traces/)

Writes:
  results/usage.csv        one row per run: tokens (uncached, cache create, cache read, out, thinking), turns,
                           seconds (model time and wall time), cost estimate, model, tool-call counts,
                           permission denials;
  results/file-access.csv  one row per file-tool call (Read, Glob, Grep, Write, Edit): run, turn, order, time,
                           tool, path or pattern relative to the run folder, outside the run folder or not,
                           denied or failed, size of the result;
  results/traces/<run>.md  a readable record of the run in order: the agent's reasoning summaries (thinking),
                           its messages, each tool call (Figma code shortened) and the final report.
"""
import csv, json, re, sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import score  # noqa: E402
from common import file_call_targets, _inside  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / ("results/smoke" if "--smoke" in sys.argv else "results/runs")
TRACES = ROOT / ("results/smoke-traces" if "--smoke" in sys.argv else "results/traces")
FILE_TOOLS = ("Read", "Glob", "Grep", "Write", "Edit")


def calls_and_results(events):
    """Pair each tool call with its result, in order."""
    results = {}
    for e in events:
        if e.get("type") == "user":
            for c in (e.get("message") or {}).get("content", []) if isinstance((e.get("message") or {}).get("content"), list) else []:
                if isinstance(c, dict) and c.get("type") == "tool_result":
                    results[c.get("tool_use_id")] = (c, e.get("timestamp"))
    out = []
    for e in events:
        if e.get("type") == "assistant":
            for c in (e.get("message") or {}).get("content", []):
                if c.get("type") == "tool_use":
                    res, _ = results.get(c.get("id"), ({}, None))
                    out.append({"tool": c.get("name", ""), "input": c.get("input", {}), "time": e.get("timestamp"), "result": res})
    return out


def result_text(res):
    c = res.get("content", "")
    if isinstance(c, list):
        c = "".join(x.get("text", "") for x in c if isinstance(x, dict))
    return str(c)


def rel(path, run_root):
    if not path:
        return ""
    p = str(path)
    return p[len(run_root):].lstrip("/") or "." if p.startswith(run_root) else p


def file_rows(run_id, turn, events, run_root):
    rows = []
    for i, c in enumerate((x for x in calls_and_results(events) if x["tool"] in FILE_TOOLS), 1):
        inp = c["input"]
        target = inp.get("file_path") or inp.get("path") or ""
        text = result_text(c["result"])
        # resolved and case-insensitive, patterns included (Amendment 6): "repo/../.." or a pattern such as
        # "/Users/**" counts as outside
        outside = [t for t in file_call_targets(inp, run_root) if not _inside(t, run_root)]
        rows.append({"run_id": run_id, "turn": turn, "order": i, "time": c["time"], "tool": c["tool"],
                     "path": rel(target, run_root) if target else "", "pattern": inp.get("pattern", ""),
                     "outside_run_folder": bool(outside),
                     "error": bool(c["result"].get("is_error")) or text.startswith("Permission") or "denied" in text[:200].lower(),
                     "result_chars": len(text)})
    return rows


def shorten(s, n):
    s = str(s)
    return s if len(s) <= n else s[:n] + f" … [{len(s) - n} more characters]"


def trace(run_id, meta, turns, run_root):
    lines = [f"# Trace: {run_id}", "", f"Version {meta.get('version')}, brief {meta.get('brief')}, status {meta.get('status')}, "
             f"started {meta.get('started')}, finished {meta.get('finished')} (local time; times below are UTC).", ""]
    for turn, events in turns:
        if not events:
            continue
        lines += [f"## Turn {turn}", ""]
        results = {}
        for e in events:
            if e.get("type") == "user" and isinstance((e.get("message") or {}).get("content"), list):
                for c in e["message"]["content"]:
                    if isinstance(c, dict) and c.get("type") == "tool_result":
                        results[c.get("tool_use_id")] = c
        for e in events:
            if e.get("type") != "assistant":
                continue
            t = (e.get("timestamp") or "")[11:19]
            for c in e["message"].get("content", []):
                if c.get("type") == "thinking" and c.get("thinking"):
                    lines += [f"**{t} reasoning (summary)**", "", "> " + c["thinking"].strip().replace("\n", "\n> "), ""]
                elif c.get("type") == "text" and c.get("text", "").strip():
                    lines += [f"**{t} message**", "", c["text"].strip(), ""]
                elif c.get("type") == "tool_use":
                    name = c.get("name", "").replace("mcp__figma-console__", "figma: ")
                    inp = c.get("input", {})
                    if c.get("name") in FILE_TOOLS:
                        what = rel(inp.get("file_path") or inp.get("path") or "", run_root) or inp.get("pattern", "")
                        arg = what + (f" (pattern {inp['pattern']})" if inp.get("pattern") and what != inp.get("pattern") else "")
                    else:
                        arg = shorten(inp.get("code") or json.dumps(inp), 600)
                    r = results.get(c.get("id"), {})
                    flag = " **error**" if r.get("is_error") else ""
                    lines += [f"**{t} {name}**{flag}", "", "```", arg, "```", ""]
        res = next((e for e in reversed(events) if e.get("type") == "result"), {})
        if res.get("result"):
            lines += ["### Final report", "", res["result"].strip(), ""]
    return "\n".join(lines) + "\n"


def wall_seconds(meta):
    try:
        f = "%Y-%m-%d %H:%M:%S"
        return (datetime.strptime(meta["finished"], f) - datetime.strptime(meta["started"], f)).total_seconds()
    except (KeyError, ValueError, TypeError):
        return ""


def main():
    rows, access = [], []
    TRACES.mkdir(parents=True, exist_ok=True)
    for d in sorted(RUNS.iterdir()) if RUNS.exists() else []:
        if not (d / "meta.json").exists():
            continue
        meta = json.loads((d / "meta.json").read_text())
        # the run's folder, named by its random token (Amendment 6); calibration runs used the run id
        run_root = meta.get("work") or f"/private/tmp/sigdec-exp2/{d.name}/repo"
        e1, e2 = score.read_stream(d / "turn1.jsonl"), score.read_stream(d / "turn2.jsonl")
        u1, u2 = score.usage_of(e1), score.usage_of(e2)
        row = {k: meta.get(k) for k in ("run_id", "kind", "version", "brief", "n", "status", "turn2_sent")}
        for k in u1:
            row[k] = (u1[k] + u2[k]) if isinstance(u1[k], (int, float)) else (u1[k] or u2[k])
        row["turn2_cost_estimate_usd"] = u2["cost_estimate_usd"]
        res = [e for e in e1 + e2 if e.get("type") == "result"]
        row["tokens_thinking"] = sum(((r.get("usage") or {}).get("output_tokens_details") or {}).get("thinking_tokens", 0) for r in res)
        row["wall_seconds"] = wall_seconds(meta)
        calls = calls_and_results(e1) + calls_and_results(e2)
        row["figma_calls"] = sum(c["tool"].startswith("mcp__figma-console__") for c in calls)
        row["file_calls"] = sum(c["tool"] in FILE_TOOLS for c in calls)
        row["permission_denials"] = sum(len(r.get("permission_denials") or []) for r in res)
        row["reasoning_summaries"] = sum(1 for e in e1 + e2 if e.get("type") == "assistant"
                                         for c in e["message"].get("content", []) if c.get("type") == "thinking" and c.get("thinking"))
        rows.append(row)
        access += file_rows(d.name, 1, e1, run_root) + file_rows(d.name, 2, e2, run_root)
        (TRACES / f"{d.name}.md").write_text(trace(d.name, meta, [(1, e1), (2, e2)], run_root))
    if not rows:
        print("no runs yet"); return
    for name, data in (("usage.csv", rows), ("file-access.csv", access)):
        if data:
            with (ROOT / "results" / (("smoke-" if "--smoke" in sys.argv else "") + name)).open("w", newline="") as f:
                w = csv.DictWriter(f, list(data[0])); w.writeheader(); w.writerows(data)
    pre = "smoke-" if "--smoke" in sys.argv else ""
    print(f"{len(rows)} runs -> results/{pre}usage.csv; {len(access)} file calls -> results/{pre}file-access.csv; "
          f"traces -> {TRACES.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
