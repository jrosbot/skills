# Convert PDF to Markdown 1.0.1

## Changes

- Declare the PDF validator's direct dependency, `pdfminer-six`, in PEP 723 script metadata.
- Execute validation with `uv run --script` and conversion with `uvx --from "markitdown[pdf]" markitdown`. Both commands provision isolated dependencies instead of assuming global packages exist.
- Store distributable source at `skills/convert-pdf-to-markdown/` for automatic `gh skill install` discovery.
- Ignore local `.agents/` and `.claude/` installations and configuration.
- Preserve the existing skill-relative asset and script paths inside the plugin ZIP.

## Distribution

Release asset: `pdf-to-markdown-1.0.1.zip`.
Expected SHA-256: `09d7882a617eabdcc850f0b7b27b65382e80670073281378daa106ad728afa56`.
Size: 625,971 bytes.

The release workflow tests the actual isolated commands and builds every plugin before attaching assets to a draft release. Publication requires separate authorization. Consult the release's `SHA256SUMS` and workflow result for the final evidence. The 1.0.0 release and its assets remain unchanged.

Install the skill independently of the plugin:

```bash
gh skill install jrosbot/skills convert-pdf-to-markdown --agent codex --scope user --pin v1.0.1
```

The plugin ZIP is intended for upload to OpenAI Platform. Platform validation, verified publisher/domain and authorized attestations are separate; no OpenAI submission or publication has been performed.
