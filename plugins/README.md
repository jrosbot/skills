# Plugins

Versioned plugin source and publication metadata. Shared skills stay in `.agents/skills/`; the packaging tool copies them into each distributable ZIP. Generated archives belong in `dist/` or GitHub Releases, not in Git source.

| Plugin | Version | State | Download |
| --- | --- | --- | --- |
| [Convert PDF to Markdown](pdf-to-markdown/) | 1.0.0 | GitHub Release published; OpenAI submission pending | [pdf-to-markdown-1.0.0.zip](https://github.com/jrosbot/skills/releases/download/v1.0.0/pdf-to-markdown-1.0.0.zip) |

Build with uv:

```bash
uv run --project tools/plugin-builder build-plugin pdf-to-markdown
```

Every plugin directory contains its portable `plugin.json`, a `build.json` mapping to the shared skills, and any plugin-specific assets. Shared icons live with their skill and are referenced at their packaged `./skills/<name>/assets/` path. The compatibility manifest and `skills/` in the ZIP are generated; do not maintain a second copy.

## GitHub Release assets

Run **Actions → Prepare plugin release → Run workflow**, choosing a bundle tag such as `v1.0.0`. Version tags pushed to the repository also run this workflow. It tests PDF conversion, discovers every `plugins/*/plugin.json`, builds all complete plugin ZIPs and attaches them plus `SHA256SUMS` to a **draft GitHub Release**. A failed build prevents release creation. The helper has no separate release.

The files are release assets, rather than temporary workflow artifacts. By default the workflow keeps the release as a draft. The explicit `publish` input publishes it after all assets are attached. Reruns can replace assets on the same draft; published releases are protected from modification.

A committed request in `.github/plugin-release.json` also triggers preparation from `main`. Its `tag` selects the bundle version; `publish: true` requests publication on GitHub after validation and asset upload. This does not submit anything to OpenAI Platform. Download the named plugin ZIP asset from the release; GitHub's automatic source archives are not plugin bundles.
