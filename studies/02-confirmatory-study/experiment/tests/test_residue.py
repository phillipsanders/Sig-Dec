#!/usr/bin/env python3
"""Regression test for deviation 1 (10 December 2026): a namespace Figma refuses is never swept."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import residue  # noqa: E402

def ev(code):
    return {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "figma_execute", "input": {"code": code}}]}}

found, unnamed = residue.namespaces([ev("figma.root.setSharedPluginData('sd','H',H);"), ev("figma.root.setSharedPluginData('sdx','H',H);"),
                                     ev("n.setSharedPluginData('my-ns','k','v');"), ev("n.setSharedPluginData('agent.store_1','k','v');")])
assert found == ["agent.store_1", "my-ns", "sdx"], found
assert unnamed is False
print("residue tests passed")
