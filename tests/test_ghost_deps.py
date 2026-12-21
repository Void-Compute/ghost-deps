"""Tests for ghost-deps tooling and manifest invariants.

Run: python -m unittest discover -s tests -v
"""

from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("ghost_deps", ROOT / "tools" / "ghost_deps.py")
gd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gd)

EXPECTED_DEPS = {
    "zluda",
    "hipinfo",
    "rocm-core",
    "hipify",
    "oidn",
    "slang-glslang",
    "optiscaler-opennr",
    "opennr-rr",
    "opennr-rr-gfx11",
    "opennr-dlssd",
    "lmxxf-runtime",
    "lmxxf-gfx1200",
    "perl",
    "nvrtc",
    "7zip",
    "7zip-extra",
}


class ManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stable_path = ROOT / "manifest" / "stable.toml"
        cls.candidate_path = ROOT / "manifest" / "candidate.toml"
        cls.stable = gd.load_manifest(cls.stable_path)
        cls.candidate = gd.load_manifest(cls.candidate_path)

    def test_every_dependency_has_layout(self):
        names = {d["name"] for d in self.stable["dependency"]}
        self.assertEqual(names, EXPECTED_DEPS)
        for dep in self.stable["dependency"]:
            self.assertIn("license", dep)
            self.assertTrue(dep["license"])
            self.assertTrue(dep["target"].startswith(".ghost/"))
            self.assertTrue(dep["source"].startswith("http"))

    def test_stable_has_no_hard_validation_errors(self):
        errors, _ = gd.validate(self.stable, strict=False)
        self.assertEqual(errors, [])

    def test_stable_is_fully_pinned_and_passes_strict(self):
        # Every stable artifact must have a pinned sha256 + URL; the promotion
        # gate (check --strict) must pass with zero errors.
        errors, warnings = gd.validate(self.stable, strict=True)
        self.assertEqual(errors, [])
        self.assertFalse(any("sha256 is not pinned" in w for w in warnings))
        self.assertFalse(any("url is not pinned" in w for w in warnings))

    def test_candidate_manifest_is_valid_but_not_promoted(self):
        errors, warnings = gd.validate(self.candidate, strict=False)
        self.assertEqual(errors, [])
        self.assertTrue(any("sha256 is not pinned" in w for w in warnings))
        self.assertEqual(self.candidate["set"], "candidate")

    def test_key_artifact_hashes_are_pinned(self):
        by_name = {d["name"]: d for d in self.stable["dependency"]}
        for name, platform, variant in [
            ("zluda", "windows", "x64"),
            ("zluda", "linux", "x64"),
            ("hipinfo", "windows", "x64"),
            ("oidn", "windows", "x64"),
            ("oidn", "linux", "x64"),
            ("slang-glslang", "windows", "x64"),
            ("rocm-core", "windows", "gfx101X"),
            ("rocm-core", "windows", "gfx1150"),
            ("rocm-core", "windows", "gfx1152"),
            ("rocm-core", "windows", "gfx1153"),
            ("optiscaler-opennr", "windows", "x64"),
            ("opennr-rr", "windows", "gfx11"),
            ("opennr-rr", "windows", "gfx12"),
            ("opennr-rr-gfx11", "windows", "gfx11"),
            ("opennr-dlssd", "windows", "x64"),
            ("lmxxf-runtime", "windows", "x64"),
            ("lmxxf-gfx1200", "windows", "gfx12"),
            ("perl", "windows", "x64"),
            ("nvrtc", "windows", "x64"),
            ("7zip", "windows", "x64"),
            ("7zip-extra", "windows", "x64"),
            ("rocm-core", "windows", "gfx110X"),
            ("rocm-core", "linux", "multiarch"),
        ]:
            art = by_name[name]["artifacts"][platform][variant]
            self.assertTrue(gd.is_pinned(art["sha256"]), f"{name} {platform}.{variant} not pinned")
            self.assertNotEqual(art["url"], "TBD")

    def test_rocm_has_per_gfx_artifacts(self):
        rocm = next(d for d in self.stable["dependency"] if d["name"] == "rocm-core")
        self.assertEqual(set(rocm["artifacts"]["windows"]), {"gfx101X", "gfx103X", "gfx110X", "gfx1150", "gfx1151", "gfx1152", "gfx1153", "gfx120X"})
        self.assertIn("multiarch", rocm["artifacts"]["linux"])
        self.assertEqual(rocm.get("min_rocm"), "10.2.0")
        self.assertEqual(rocm.get("min_windows_build"), 22000)

    def test_every_dependency_declares_min_rocm(self):
        for dep in self.stable["dependency"]:
            self.assertIn("min_rocm", dep, f"{dep['name']} missing min_rocm")
            self.assertTrue(dep["min_rocm"] == "none" or gd.re.match(r"^\d+\.\d+(?:\.\d+)?$", dep["min_rocm"]))
        by_name = {d["name"]: d["min_rocm"] for d in self.stable["dependency"]}
        for name in ("zluda", "rocm-core", "oidn", "optiscaler-opennr", "opennr-rr", "opennr-rr-gfx11", "opennr-dlssd", "lmxxf-runtime", "lmxxf-gfx1200"):
            self.assertEqual(by_name[name], "10.2.0", f"{name} min_rocm")
        for name in ("hipinfo", "hipify", "slang-glslang", "perl", "nvrtc", "7zip", "7zip-extra"):
            self.assertEqual(by_name[name], "none", f"{name} min_rocm")
        z = {d["name"]: d for d in self.stable["dependency"]}
        self.assertEqual(z["7zip"].get("skip_if"), "system-7zip")
        self.assertEqual(z["7zip-extra"].get("skip_if"), "system-7zip")
        self.assertEqual(z["7zip-extra"]["artifacts"]["windows"]["x64"].get("format"), "7z")

    def test_lock_roundtrip_and_verify(self):
        lock = gd.build_lock(self.stable, "stable.toml")
        self.assertEqual(lock["set"], "stable")
        self.assertEqual(len(lock["dependencies"]), len(self.stable["dependency"]))
        self.assertEqual(gd.verify_lock(self.stable, lock), [])
        # Tamper with one hash and make sure verify catches it.
        broken = json.loads(json.dumps(lock))
        broken["dependencies"][0]["artifacts"]["windows"]["x64"]["sha256"] = "0" * 64
        self.assertTrue(gd.verify_lock(self.stable, broken))

    def test_notices_cover_all_dependencies_and_nvrtc_policy(self):
        text = gd.render_notices(self.stable)
        for name in EXPECTED_DEPS:
            self.assertIn(name, text)
        self.assertIn("NVRTC", text)
        self.assertIn("does not bundle NVRTC", text)

    def test_unsafe_target_rejected(self):
        bad = {"schema": 1, "set": "candidate", "dependency": [{
            "name": "x", "version": "1", "source": "https://x", "license": "MIT",
            "target": "C:/Windows/evil", "usage": "x", "install": "file",
            "artifacts": {"windows": {"x64": {"file": "a", "sha256": "TBD", "url": "TBD"}}},
        }]}
        errors, _ = gd.validate(bad)
        self.assertTrue(any("unsafe target" in e or "under .ghost" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
