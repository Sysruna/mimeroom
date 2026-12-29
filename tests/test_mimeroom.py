import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import unittest
from mimeroom.core import MimeRoomEngine

class MimeRoomTests(unittest.TestCase):
    def test_cc_by_attribution(self):
        e = MimeRoomEngine()
        self.assertEqual(e.register_pack({"pack_id": "c1", "license": "CC-BY-4.0"})[0], 422)
        st, d = e.register_pack({"pack_id": "c1", "license": "CC-BY-4.0", "author": "Blender", "sourceUrl": "https://example.org", "licenseUrl": "https://creativecommons.org/licenses/by/4.0/", "modifications": "vrm"})
        self.assertEqual(st, 200); self.assertEqual(d["pack"]["zone"], "zone-2-asset-pack")
    def test_zero_gpu_visemes(self):
        _, d = MimeRoomEngine().visemes({"rms_frames": [0.01, 0.7, 0.8], "centroid_hz": [500, 1200, 2600]})
        self.assertFalse(d["gpuRequired"]); self.assertEqual([k["expression"] for k in d["keyframes"]], ["neutral", "aa", "ee"])
    def test_presence_fuzzing(self):
        _, d = MimeRoomEngine().update_presence({"actor_id": "a1", "lat": 37.566512, "lon": 126.978012, "visibility": "friends"})
        self.assertFalse(d["presence"]["exactStored"]); self.assertNotIn("37.566512", d["presence"]["fuzzedCell"])
