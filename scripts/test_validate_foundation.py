"""Regression checks for the narrow docs/rag exception and link-scan boundaries."""
import tempfile
import unittest
from pathlib import Path

from validate_foundation import current_markdown, validate_documentation_layout


class DocumentationLayoutTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)

    def write(self, path):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("# Contexto\n", encoding="utf-8")

    def test_canonical_layout_without_rag_remains_valid(self):
        self.write("Documentación/VISION.md")
        validate_documentation_layout(self.root)

    def test_rag_markdown_is_allowed(self):
        self.write("docs/rag/01_arquitectura_y_modulos.md")
        validate_documentation_layout(self.root)

    def test_sources_outside_canonical_folder_are_rejected(self):
        paths = ("docs/VISION.md", "docs/contracts/api.json", "Documentacion/VISION.md", "contracts/api.json", "docs/rag/api.json", "docs/rag/contracts/api.md")
        for path in paths:
            with self.subTest(path=path), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                target = root / path
                target.parent.mkdir(parents=True)
                target.write_text("{}", encoding="utf-8")
                with self.assertRaises(ValueError):
                    validate_documentation_layout(root)

    def test_link_scan_keeps_project_markdown_and_ignores_generated_files(self):
        current = {"README.md", "Documentación/VISION.md", "docs/rag/contexto.md", "apps/mobile/README.md"}
        excluded = {".venv/README.md", "apps/admin-web/node_modules/package/README.md", "apps/mobile/.dart_tool/README.md", "apps/mobile/build/README.md", "Documentación/Historial/README.md", ".qa/README.md"}
        for path in current | excluded:
            self.write(path)
        actual = {p.relative_to(self.root).as_posix() for p in current_markdown(self.root)}
        self.assertEqual(actual, current)


if __name__ == "__main__":
    unittest.main()
