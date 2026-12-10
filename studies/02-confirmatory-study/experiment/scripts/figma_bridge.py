#!/usr/bin/env python3
"""A minimal MCP stdio client for the Figma Console server, so scripts (never a model) can read and clean
the design file: export a page as JSON and PNG, and delete it (requirements R1.5, R2.6).

    with FigmaBridge(mcp_config_path) as fb:
        fb.execute("return figma.root.name")
"""
import base64, json, os, subprocess, threading, time
from pathlib import Path


class FigmaBridge:
    def __init__(self, mcp_config, file_key, file_name, server="figma-console", timeout=120):
        self.file_key, self.file_name = file_key, file_name
        cfg = json.loads(Path(mcp_config).read_text())["mcpServers"][server]
        env = dict(os.environ, **cfg.get("env", {}))
        self.p = subprocess.Popen([cfg["command"], *cfg.get("args", [])], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, env=env, text=True, bufsize=1)
        self.timeout, self.n, self.lock = timeout, 0, threading.Lock()

    def _rpc(self, method, params=None, notify=False):
        with self.lock:
            msg = {"jsonrpc": "2.0", "method": method, "params": params or {}}
            if not notify:
                self.n += 1
                msg["id"] = self.n
            self.p.stdin.write(json.dumps(msg) + "\n")
            self.p.stdin.flush()
            if notify:
                return None
            deadline = time.time() + self.timeout
            while time.time() < deadline:
                line = self.p.stdout.readline()
                if not line:
                    raise RuntimeError("figma-console server exited")
                try:
                    r = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if r.get("id") == msg["id"]:
                    if "error" in r:
                        raise RuntimeError(r["error"])
                    return r["result"]
            raise TimeoutError(method)

    def __enter__(self):
        self._rpc("initialize", {"protocolVersion": "2024-11-05", "capabilities": {},
                                 "clientInfo": {"name": "sigdec-runner", "version": "1"}})
        self._rpc("notifications/initialized", notify=True)
        return self

    def __exit__(self, *a):
        self.p.terminate()

    def call(self, tool, args):
        res = self._rpc("tools/call", {"name": tool, "arguments": args})
        return res.get("content", [])

    def execute(self, code, timeout_ms=60000, retries=20):
        """Run plugin code. Waits for the desktop bridge to connect on first use."""
        last = None
        for _ in range(retries):
            # Always name the target file, and refuse to run anywhere else: other files open in Figma
            # (client material) must never be touched.
            guard = (f"if (figma.root.name !== {json.dumps(self.file_name)}) "
                     f"throw new Error('WRONG FILE: ' + figma.root.name);\n")
            content = self.call("figma_execute", {"code": guard + code, "timeout": timeout_ms, "fileKey": self.file_key})
            text = "".join(c.get("text", "") for c in content if c.get("type") == "text")
            try:
                data = json.loads(text)
            except json.JSONDecodeError:
                data = {"success": False, "error": text}
            if data.get("success"):
                return data.get("result")
            last = data.get("error")
            if "WRONG FILE" in str(last):
                raise RuntimeError(last)
            if "not connected" in str(last).lower() or "no figma" in str(last).lower() or "bridge" in str(last).lower():
                time.sleep(3)
                continue
            raise RuntimeError(last)
        raise RuntimeError(f"figma bridge not ready: {last}")

    def export_png(self, node_id, out_path, scale=1):
        """Export a node as PNG through the guarded execute call (the screenshot tool cannot be pinned to a file)."""
        code = (f"const n=await figma.getNodeByIdAsync({json.dumps(node_id)}); if(!n) throw new Error('no node');"
                f"const b=await n.exportAsync({{format:'PNG',constraint:{{type:'SCALE',value:{scale}}}}});"
                "let s=''; for(let i=0;i<b.length;i+=8192) s+=String.fromCharCode.apply(null,b.subarray(i,i+8192));"
                "return figma.base64Encode ? figma.base64Encode(b) : btoa(s);")
        Path(out_path).write_bytes(base64.b64decode(self.execute(code, timeout_ms=120000)))
        return True


def open_figma_files(fb):
    """Names of every file the desktop bridge is connected to. Call after a successful execute()."""
    content = fb.call("figma_list_open_files", {})
    text = "".join(c.get("text", "") for c in content if c.get("type") == "text")
    try:
        return [f["fileName"] for f in json.loads(text).get("files", [])]
    except (json.JSONDecodeError, AttributeError):
        return []
