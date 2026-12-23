# Plugins

Versioned plugin source and publication metadata. Shared skills stay in `.agents/skills/`; the packaging script copies them into each distributable ZIP. Generated archives belong in `dist/` or GitHub Releases, not in Git source.

| Plugin | Version | State |
| --- | --- | --- |
| [Convert PDF to Markdown](pdf-to-markdown/) | 1.0.0 | Preparation; original PDF2MD icon transfer pending |

Build with Python 3.10 or later:

```bash
python3 scripts/build_plugin.py pdf-to-markdown
```

Every plugin directory contains its portable `plugin.json`, a `build.json` mapping to the shared skills, and any plugin-specific assets. Shared icons live with their skill and are referenced at their packaged `./skills/<name>/assets/` path. The compatibility manifest and `skills/` in the ZIP are generated; do not maintain a second copy.
