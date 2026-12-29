# SPDX-License-Identifier: Apache-2.0
"""Zero-GPU VRM 1.0 viseme generator, CC BY 4.0 attribution guard & fuzzed presence room."""
from __future__ import annotations
from typing import Any

VISIBILITY_TIERS = ("owner_only", "trusted_circle", "friends", "verified_agents", "public_summary")

class MimeRoomEngine:
    def __init__(self) -> None:
        self._packs: list[dict[str, Any]] = []
        self._presence: dict[str, dict[str, Any]] = {}

    def register_pack(self, payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
        pid, lic = str(payload.get("pack_id") or "").strip(), str(payload.get("license") or "").strip()
        if not pid or not lic: return 400, {"error": "invalid_pack", "detail": "pack_id and license required"}
        if lic.upper() == "CC-BY-4.0":
            missing = [k for k in ("author", "sourceUrl", "licenseUrl", "modifications") if not str(payload.get(k) or "").strip()]
            if missing: return 422, {"error": "cc_by_attribution_incomplete", "detail": f"Missing CC BY 4.0 fields: {', '.join(missing)}"}
        item = {"pack_id": pid, "license": lic, "zone": "zone-2-asset-pack" if lic.upper() == "CC-BY-4.0" else "zone-1-permissive", "author": payload.get("author", ""), "sourceUrl": payload.get("sourceUrl", ""), "licenseUrl": payload.get("licenseUrl", ""), "modifications": payload.get("modifications", "")}
        self._packs.append(item)
        return 200, {"ok": True, "pack": item}

    def list_packs(self) -> dict[str, Any]:
        return {"count": len(self._packs), "packs": list(self._packs)}

    def visemes(self, payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
        frames = payload.get("rms_frames")
        if not isinstance(frames, list): return 400, {"error": "rms_frames_required", "detail": "rms_frames list required"}
        fms = max(10, min(500, int(payload.get("frame_ms") or 50)))
        hzs = payload.get("centroid_hz") if isinstance(payload.get("centroid_hz"), list) else []
        kfs = []
        for i, r in enumerate(frames):
            rms, hz = max(0.0, min(1.0, float(r))), float(hzs[i]) if i < len(hzs) else 1200.0
            expr, w = ("neutral", 1.0) if rms < 0.05 else (("ee" if hz >= 2400 else "ih" if hz >= 1800 else "ou" if hz <= 700 else "oh" if hz <= 1050 else "aa"), round(rms, 3))
            kfs.append({"tMs": i * fms, "expression": expr, "weight": w})
        return 200, {"gpuRequired": False, "vrmVersion": "1.0", "frameMs": fms, "keyframes": kfs}

    def update_presence(self, payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
        aid, vis = str(payload.get("actor_id") or "").strip(), str(payload.get("visibility") or "owner_only")
        if not aid or vis not in VISIBILITY_TIERS: return 400, {"error": "invalid_presence", "detail": "valid actor_id and visibility required"}
        try: lat, lon = float(payload["lat"]), float(payload["lon"])
        except (KeyError, TypeError, ValueError): return 400, {"error": "invalid_coordinates", "detail": "numeric lat and lon required"}
        entry = {"actor_id": aid, "visibility": vis, "fuzzedCell": f"{round(round(lat / 0.02) * 0.02, 2):.2f},{round(round(lon / 0.02) * 0.02, 2):.2f}", "exactStored": False}
        self._presence[aid] = entry
        return 200, {"ok": True, "presence": entry}
