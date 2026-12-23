# Plugin builder

Package for building plugin ZIPs from this repository's `plugins/` metadata and shared skills. It uses only Python's standard library.

From the skills repository root:

```bash
uvx --from "git+https://github.com/jrosbot/skills.git#subdirectory=tools/plugin-builder" build-plugin pdf-to-markdown
```

For local development:

```bash
uv run --project tools/plugin-builder build-plugin pdf-to-markdown
```

Run from the target repository root, or pass `--repo /path/to/skills`. The installed tool reads plugin and skill files from that target repository, rather than its installation directory. ZIPs default to `<repo>/dist/`.

Options: `--output-dir PATH`, `--icon ORIGINAL.png`, and `--draft` for an explicitly incomplete archive. Existing ZIPs are never overwritten. The shared skill icon is reused directly from its packaged `skills/<name>/assets/` path.

The GitHub command requires GitHub access for the initial package download. `uvx` installs the tool in an isolated environment; it does not require publishing to PyPI. Pin the Git URL to a commit or tag for a reproducible tool version.
