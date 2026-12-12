import contextlib
import importlib.util
import io
import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location(
    "wikijs_import", ROOT / "00-administration/02-operations-wikijs/prepare-wikijs-import.py"
)
if spec is None or spec.loader is None:
    raise ImportError("Impossible de charger prepare-wikijs-import.py")
imp = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = imp
spec.loader.exec_module(imp)


class ExistingFrontMatterTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        (self.root / "docs").mkdir()
        self.source = self.root / "docs/glossaire.md"
        self.header = "---\ntitle: Ancien\neditor: visual\n---\n"
        self.source.write_text(self.header + "\n# Glossaire\n\nDNS\n", encoding="utf-8")
        self.root_patch = mock.patch.object(imp, "ROOT", self.root)
        self.directories_patch = mock.patch.object(imp, "SOURCE_DIRECTORIES", ("docs",))
        self.categories_patch = mock.patch.object(imp, "CATEGORY_TITLES", {"docs": "Docs"})
        for patch in (self.root_patch, self.directories_patch, self.categories_patch):
            patch.start()
            self.addCleanup(patch.stop)

    def test_import_and_manual_exports_do_not_duplicate_source_metadata(self):
        pages, _ = imp.source_pages()
        self.assertEqual(pages[0].title, "Glossaire")
        self.assertEqual(pages[0].description, "DNS")
        self.assertEqual(self.source.read_text(encoding="utf-8"), self.header + "\n# Glossaire\n\nDNS\n")

        standard = self.root / "standard"
        manual = self.root / "manual"
        imp.write_tree(standard, pages, False)
        imp.write_manual_tree(manual, pages, False)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(imp.validate_tree(standard), 0)
            self.assertEqual(imp.validate_manual_tree(manual), 0)
        imported = (standard / "docs/glossaire.md").read_text(encoding="utf-8")
        self.assertEqual(imported.count("\n---\n"), 1)
        self.assertIn("editor: markdown", imported)
        self.assertNotIn("editor: visual", imported)
        self.assertEqual((manual / "docs/glossaire.md").read_text(encoding="utf-8"), "# Glossaire\n\nDNS\n")

    def test_glossary_source_update_preserves_existing_header(self):
        def link(pages):
            return [replace(page, content=page.content.replace("DNS", "[[Glossary:DNS]]")) for page in pages], 1

        args = ["prepare-wikijs-import.py", "--glossary-in-sources", "--output", str(self.root / "export")]
        with mock.patch.object(sys, "argv", args), mock.patch.object(imp, "link_glossary_terms", side_effect=link):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(imp.main(), 0)
        self.assertEqual(
            self.source.read_text(encoding="utf-8"),
            self.header + "\n# Glossaire\n\n[[Glossary:DNS]]\n",
        )


class SoftwareDocumentationTests(unittest.TestCase):
    def test_category_is_included_in_source_pages_and_navigation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in imp.SOURCE_DIRECTORIES:
                (root / name).mkdir()
            (root / "07-documentation-logiciels/wikijs.md").write_text(
                "# Wiki.js\n\n- **Tags** : `wikijs`\n", encoding="utf-8"
            )
            with mock.patch.object(imp, "ROOT", root):
                pages, _ = imp.source_pages()
            self.assertIn("07-documentation-logiciels/wikijs", [page.route for page in pages])
            self.assertEqual(imp.CATEGORY_TITLES["07-documentation-logiciels"], "Documentation logiciels")


if __name__ == "__main__":
    unittest.main()
