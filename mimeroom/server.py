# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations
from typing import Any
from mimeroom.core import MimeRoomEngine
from mimeroom.http_base import make_handler, problem_json

TOOLS = [
    {"name": "mimeroom_list_packs", "description": "List VRM 1.0 asset packs with Zone-2 attribution.", "inputSchema": {"type": "object"}},
    {"name": "mimeroom_visemes", "description": "Generate zero-GPU VRM 1.0 viseme keyframes.", "inputSchema": {"type": "object", "required": ["rms_frames"]}},
    {"name": "mimeroom_update_presence", "description": "Update privacy-fuzzed presence tier.", "inputSchema": {"type": "object", "required": ["actor_id", "lat", "lon"]}},
]

def create_handler():
    eng = MimeRoomEngine()
    def call_tool(name: str, args: dict[str, Any]):
        if name == "mimeroom_list_packs": return 200, eng.list_packs()
        if name == "mimeroom_visemes": return eng.visemes(args)
        if name == "mimeroom_update_presence": return eng.update_presence(args)
        return 404, {"error": "unknown_tool", "detail": name}
    def route(method: str, path: str, body: dict[str, Any], tid: str):
        if method == "GET" and path == "/v1/assets/packs": return 200, eng.list_packs(), False
        m = {("POST", "/v1/assets/register"): eng.register_pack, ("POST", "/v1/lipsync/visemes"): eng.visemes, ("POST", "/v1/stage/presence"): eng.update_presence}
        if (method, path) in m:
            st, d = m[(method, path)](body)
            return (st, problem_json(st, d["error"], "Error", d["detail"], path, tid), True) if st >= 400 else (st, d, False)
        return None
    return make_handler(TOOLS, call_tool, route)
