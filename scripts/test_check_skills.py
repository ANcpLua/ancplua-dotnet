"""Regression checks for complete package validator coverage."""
import json
from pathlib import Path
import tempfile
import unittest
from check_skills import package_scopes, verify_coverage


class CoverageTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.packages = {}
        for name in ("first", "second"):
            package = self.root / "packages" / name
            skill = package / "skills" / name / "SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_text("---\nname: " + name + "\ndescription: Fixture skill.\n---\n")
            (package / "plugin.json").write_text(json.dumps({"name": name}))
            self.packages[name] = ("packages/" + name, "plugin.json")

    def test_all_packages_are_discovered(self):
        self.assertEqual(["packages/first/skills", "packages/second/skills"], package_scopes(self.root, self.packages))

    def test_missing_skill_directory_cannot_silently_reduce_coverage(self):
        (self.root / "packages/second/skills/second/SKILL.md").unlink()
        with self.assertRaisesRegex(ValueError, "no discoverable skills"):
            package_scopes(self.root, self.packages)

    def test_matching_count_does_not_hide_duplicate_or_wrong_skill(self):
        scopes = package_scopes(self.root, self.packages)
        report = {"counts": {"skillCount": 2}, "skills": [
            {"skillMdPath": "packages/first/skills/first/SKILL.md"},
            {"skillMdPath": "packages/second/skills/second/SKILL.md"}]}
        self.assertEqual(2, verify_coverage(self.root, scopes, report))
        for wrong in ("packages/first/skills/first/SKILL.md", "packages/second/skills/wrong/SKILL.md"):
            with self.subTest(wrong=wrong):
                report["skills"][1]["skillMdPath"] = wrong
                with self.assertRaisesRegex(ValueError, "exactly once"):
                    verify_coverage(self.root, scopes, report)

    def test_source_cannot_escape_repository(self):
        self.packages["first"] = ("../outside", "plugin.json")
        with self.assertRaisesRegex(ValueError, "escapes repository"):
            package_scopes(self.root, self.packages)

    def test_package_identity_is_checked(self):
        (self.root / "packages/first/plugin.json").write_text(json.dumps({"name": "other"}))
        with self.assertRaisesRegex(ValueError, "identity mismatch"):
            package_scopes(self.root, self.packages)


if __name__ == "__main__":
    unittest.main()
