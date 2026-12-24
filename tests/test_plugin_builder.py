"""Exercise MCP packaging and protect endpoint credentials from public archives."""

import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('builder', ROOT / 'tools/plugin-builder/src/diar_plugin_builder/cli.py')
builder = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(builder)


class MCPPackaging(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        for directory in ('plugins', 'skills'):
            shutil.copytree(ROOT / directory, self.repo / directory)
        self.mcp_path = self.repo / 'plugins/pdf-to-markdown/mcp.json'
        self.mcp = json.loads(self.mcp_path.read_text())

    def build(self):
        self.mcp_path.write_text(json.dumps(self.mcp))
        return builder.build('pdf-to-markdown', self.repo / 'dist', repo=self.repo)

    def test_includes_connection_and_retains_skill_resources(self):
        with zipfile.ZipFile(self.build()) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(json.loads(archive.read('mcp.json')), self.mcp)
            self.assertIn('skills/convert-pdf-to-markdown/scripts/check_pdf.py', archive.namelist())
            builder.check_png(archive.read('skills/convert-pdf-to-markdown/assets/icon.png'))

    def test_rejects_embedded_endpoint_credentials(self):
        self.mcp['mcpServers']['pdf2md']['url'] = 'https://user:secret@example.com/mcp'
        with self.assertRaisesRegex(ValueError, 'without embedded credentials'):
            self.build()

    def test_rejects_fixed_authorization_headers(self):
        self.mcp['mcpServers']['pdf2md']['headers'] = {'Authorization': 'Bearer secret'}
        with self.assertRaisesRegex(ValueError, 'credentials'):
            self.build()


if __name__ == '__main__':
    unittest.main()
