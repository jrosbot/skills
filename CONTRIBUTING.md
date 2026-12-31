# Contributing

## Repository layout

- `skills/<name>/`: distributable skill source, including `SKILL.md` and any `scripts/`, `references/` or `assets/`.
- `plugins/<name>/`: plugin manifests, source mappings and release notes.
- `tools/plugin-builder/`: internal ZIP packaging helper.
- `tests/`: integration checks.

Keep a single source for each skill and icon. A plugin's `build.json` maps its packaged skills to the corresponding `skills/` directories.

Local `.agents/` and `.claude/` folders are ignored by this repository's `.gitignore`. They can hold local installations or host-specific configuration during development; do not use them as the distributable source.

## Skill changes

Keep the skill directory name and `SKILL.md` frontmatter name aligned. Resolve bundled resources relative to the installed skill directory rather than the repository root.

Declare a bundled script's external Python dependencies explicitly. The PDF validator uses `uv run --no-project --with pdfminer-six python <skill>/scripts/check_pdf.py <input.pdf>`; conversion uses `uvx --from "markitdown[pdf]" markitdown`. Keep dependencies explicit in the commands rather than inline script metadata. Installation through `gh skill` copies these resources with the skill.

Keep the root and plugin READMEs focused on installation, usage, requirements and downloads. Put development, testing and release procedures in this guide.

## Checks

Run the conversion integration checks:

```bash
uv run --no-project --python 3.12 python -m unittest discover -s tests -p test_pdf_to_markdown.py -v
```

The tests provision isolated uv caches and tool directories. They exercise validation and conversion without preinstalling MarkItDown into the test runner.

Run the video-guide checks (the integration test uses FFmpeg and ffprobe with an original synthetic silent video; no YouTube or model downloads):

```bash
uv run --no-project --python 3.12 python -m unittest discover -s tests -p test_video_to_visual_guide.py -v
```

To check local skill discovery without installing into this repository's agent folders, choose a fresh temporary destination:

```bash
gh skill install . convert-pdf-to-markdown --from-local --dir /path/to/temporary-install
```

## Build a plugin

From the repository root:

```bash
uv run --project tools/plugin-builder build-plugin pdf-to-markdown
```

Alternatively:

```bash
uvx --from "git+https://github.com/jrosbot/skills.git#subdirectory=tools/plugin-builder" build-plugin pdf-to-markdown
```

The helper reads `plugins/<name>/plugin.json` and `build.json`, copies shared resources, generates a synchronized compatibility manifest and writes `dist/<name>-<version>.zip`. Referenced icons must exist and meet the checked PNG requirements. Existing ZIPs are never overwritten.

Use `--draft` only for an explicitly incomplete preparation archive. See [the helper's options](tools/plugin-builder/README.md).

## Plugin releases

1. Update the plugin version and supported release metadata.
2. Run the tests and inspect the complete ZIP, including both manifests, all referenced resources and dependency declarations.
3. Run **Actions → Prepare plugin release → Run workflow** with a new bundle tag. The workflow discovers every `plugins/*/plugin.json`, builds all ZIPs, computes `SHA256SUMS` and attaches them to a draft GitHub Release.
4. Review the draft and publish it when authorized. The workflow's explicit `publish` input controls publication; its default is false.

A request committed to `.github/plugin-release.json` also triggers preparation from `main`. Its `tag` selects the bundle version and `publish` controls whether the draft becomes public. A new version tag pushed to the repository also prepares a draft. To rebuild an existing draft after a source change, increment the request's `revision`; the workflow builds from that triggering commit and updates the draft target.

Failed builds prevent release creation. Reruns can replace assets on an existing draft; the workflow refuses to alter published releases. Preserve older releases and publish fixes under a new version. The packaging helper has no separate release.

Once a release is public, update the user-facing download links. Attach the generated plugin ZIPs as release assets; GitHub's automatic source archives are not plugin bundles.

Publishing on GitHub does not submit or publish anything in OpenAI Platform. Platform validation, verified publisher/domain and authorized attestations remain separate.
