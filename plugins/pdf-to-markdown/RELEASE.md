# Convert PDF to Markdown 1.0.1

## Changes

- Resize the shared plugin icon to 1024 × 1024 pixels (553,470 bytes) and enforce the upload portal's 1024-pixel / 1 MiB limits in the builder.

- Request the PDF validator's dependency explicitly in its command: `uv run --no-project --with pdfminer-six python ...`.
- Keep the validator as plain Python, without inline dependency metadata. Execute conversion with `uvx --from "markitdown[pdf]" markitdown`. Both commands provision isolated dependencies instead of assuming global packages exist.
- Store distributable source at `skills/convert-pdf-to-markdown/` for automatic `gh skill install` discovery.
- Ignore local `.agents/` and `.claude/` installations and configuration.
- Preserve the existing skill-relative asset and script paths inside the plugin ZIP.

## Distribution

Release asset: `pdf-to-markdown-1.0.1.zip`.
Checksums are recorded in the release's `SHA256SUMS` asset.

The release workflow tests the actual isolated commands and builds every plugin before attaching assets to a draft release. Publication requires separate authorization. Consult the release's `SHA256SUMS` and workflow result for the final evidence. The 1.0.0 release and its assets remain unchanged.

Install the skill independently of the plugin:

```bash
gh skill install jrosbot/skills convert-pdf-to-markdown --agent codex --scope user --pin v1.0.1
```

The plugin ZIP is intended for upload to OpenAI Platform. Platform validation, verified publisher/domain and authorized attestations are separate; no OpenAI submission or publication has been performed.
