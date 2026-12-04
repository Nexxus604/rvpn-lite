import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch


spec = importlib.util.spec_from_file_location("mirror", Path(__file__).resolve().parents[1] / "scripts/mirror.py")
mirror = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mirror)


class MirrorCacheTest(unittest.TestCase):
    def simulate(self, packages, *, changed=False, mismatch=False):
        current = b"current"
        digest = hashlib.sha256(current).hexdigest()
        name = "R-VPN-Lite.apk"
        raw = json.dumps({"version": "0.3.18", "build": 63, "files": {
            "android": {"name": name, "sha256": digest, "size": len(current)}
        }}).encode()
        reads = []
        manifest_reads = []

        def fetch(url, dest=None):
            if dest is not None:
                self.assertTrue(url.endswith(f"/{name}?sha256={digest}"))
                reads.append(url)
                dest.write_bytes(packages[min(len(reads) - 1, len(packages) - 1)])
                return
            if url.endswith("version.json"):
                manifest_reads.append(url)
                return raw + b" " if changed and len(manifest_reads) > 1 else raw
            return f"{digest}  {name}\n".encode()

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with patch.object(mirror, "DRY", True), patch.object(mirror, "DIST", root), \
                 patch.object(mirror, "fetch", side_effect=fetch), patch.object(mirror.time, "sleep"), \
                 patch.object(mirror, "gh", return_value=Mock(returncode=1)) as gh:
                if mismatch:
                    with self.assertRaisesRegex(SystemExit, "does not match"):
                        mirror.main()
                else:
                    mirror.main()
                self.assertEqual([call.args[:2] for call in gh.call_args_list], [("release", "view")])
            if changed or mismatch:
                self.assertFalse((root / "version.json").exists())
            else:
                self.assertEqual((root / name).read_bytes(), current)
                self.assertEqual((root / "version.json").read_bytes(), raw)
        return len(reads)

    def test_fresh_asset(self):
        self.assertEqual(self.simulate([b"current"]), 1)

    def test_stale_then_current(self):
        self.assertEqual(self.simulate([b"expired", b"current"]), 2)

    def test_persistent_mismatch(self):
        self.assertEqual(self.simulate([b"expired"], mismatch=True), 3)

    def test_release_changed_while_fetching(self):
        self.assertEqual(self.simulate([b"expired"], changed=True), 1)
