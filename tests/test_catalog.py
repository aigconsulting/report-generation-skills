"""Controlli del catalogo: check_skills, file Python non tracciati, lunghezza delle SKILL."""
import hashlib
import importlib.util
import pathlib
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("check_skills", ROOT / "scripts" / "check_skills.py")
cs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)


class CatalogTests(unittest.TestCase):
    def test_check_skills_passes(self):
        self.assertEqual(cs.main(), 0)

    def test_cases_format_detected(self):
        path = ROOT / "report-generation" / "references" / "test-cases.md"
        self.assertEqual(cs.check_cases(path), [])

    def test_skill_md_short(self):
        for p in ROOT.glob("*/SKILL.md"):
            with self.subTest(p.parent.name):
                self.assertLessEqual(len(p.read_text(encoding="utf-8").splitlines()), 70)

    def test_pycache_ignored_and_untracked(self):
        self.assertIn("__pycache__/", (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines())
        r = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True)
        if r.returncode == 0:
            self.assertFalse([f for f in r.stdout.splitlines() if "__pycache__" in f or f.endswith(".pyc")])

    def test_common_validator_identical(self):
        # Validatore comune 1.1, identico nei repo metodologici (repo pilota gap-analysis-skills, revisione dopo la prova cieca 1).
        data = (ROOT / "scripts" / "validate_methodology.py").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), VALIDATOR_SHA256)


VALIDATOR_SHA256 = "40baeb46a14f86c187214adaf2d90711a8aca1f4838c4d423a03893d5e2a621f"


if __name__ == "__main__":
    unittest.main()
