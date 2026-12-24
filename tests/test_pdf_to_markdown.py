"""Integration checks using the real MarkItDown CLI and synthetic PDF fixtures."""

from pathlib import Path
import shutil
import os
import subprocess
import tempfile
import unittest


def pdf(text=None):
    stream = b"" if text is None else ("BT /F1 18 Tf 50 700 Td (" + text + ") Tj ET").encode("ascii")
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n" + stream + b"\nendstream",
    ]
    content = b"%PDF-1.4\n"
    offsets = []
    for index, obj in enumerate(objects, 1):
        offsets.append(len(content))
        content += str(index).encode() + b" 0 obj\n" + obj + b"\nendobj\n"
    xref = len(content)
    content += b"xref\n0 6\n0000000000 65535 f \n"
    content += b"".join(f"{offset:010d} 00000 n \n".encode() for offset in offsets)
    content += b"trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n" + str(xref).encode() + b"\n%%EOF\n"
    return content


class Conversion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.uv = shutil.which("uv")
        cls.uvx = shutil.which("uvx")
        if cls.uv is None or cls.uvx is None:
            raise RuntimeError("Integration checks require uv and uvx")
        isolated = tempfile.TemporaryDirectory(prefix="pdf2md-dependencies-")
        cls.addClassCleanup(isolated.cleanup)
        cls.env = os.environ.copy()
        for key in ("PYTHONPATH", "PYTHONHOME", "VIRTUAL_ENV"):
            cls.env.pop(key, None)
        cls.env["UV_CACHE_DIR"] = str(Path(isolated.name) / "cache")
        cls.env["UV_TOOL_DIR"] = str(Path(isolated.name) / "tools")

    def convert(self, data):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name) / "path with spaces"
        root.mkdir()
        source, output = root / "input document.pdf", root / "output document.md"
        source.write_bytes(data)
        validator = Path(__file__).resolve().parents[1] / "skills/convert-pdf-to-markdown/scripts/check_pdf.py"
        validation = subprocess.run([self.uv, "run", "--no-project", "--with", "pdfminer-six", "python", str(validator), str(source)], env=self.env, text=True, capture_output=True, timeout=120)
        if validation.returncode:
            return validation, output
        result = subprocess.run(
            [self.uvx, "--from", "markitdown[pdf]", "markitdown", str(source), "-o", str(output)],
            env=self.env, text=True, capture_output=True, timeout=180,
        )
        return result, output

    def test_extracts_actual_text_with_quoted_paths(self):
        text = "PDF2MD release smoke test 2026"
        result, output = self.convert(pdf(text))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(output.is_file())
        self.assertIn(text, " ".join(output.read_text().split()))

    def test_empty_pdf_does_not_invent_text(self):
        result, output = self.convert(pdf())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(output.read_text().strip(), "")

    def test_corrupt_pdf_fails(self):
        result, output = self.convert(b"%PDF-1.4\nThis is not a valid PDF.\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Cannot read PDF structure", result.stderr)
        self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
