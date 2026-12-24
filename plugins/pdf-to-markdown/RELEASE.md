# Convert PDF to Markdown 1.0.0

## Release notes

Convert accessible, text-based PDFs into Markdown using MarkItDown in a compatible execution environment.

- Validates PDF structure before conversion, preventing malformed files from being accepted through a non-PDF fallback.
- Checks converter prerequisites and requests the PDF dependency extra when using uv.
- Preserves existing output files by choosing an unused filename.
- Checks extracted text before reporting success.
- Explains that scanned or image-only PDFs can require OCR.
- No MCP server, account connection or payments.
- Publisher: The ducks in a row.
- Intended availability: all countries offered by the platform.

## Release artifact

Expected filename: `pdf-to-markdown-1.0.0.zip`.

Build from the repository root:

```bash
uv run --project tools/plugin-builder build-plugin pdf-to-markdown
```

The archive contains both synchronized manifests, the shared skill and its original icon. The helper is an internal tool and has no separate release.

## Validation status

- Helper wheel, source distribution and local uvx execution: passed during preparation.
- Shared icon packaging: passed with a temporary local fixture; this is not evidence that the final original icon has been supplied or inspected.
- Real MarkItDown integration: all three tests passed on commit `784b13bd49dbac467472765cb16c7deabc60c9d8`. [GitHub Actions evidence](https://github.com/jrosbot/skills/actions/runs/51411965693). Coverage includes text extraction with spaces in file paths, empty PDFs and rejection of invalid PDFs before conversion. These checks do not test an agent following every skill instruction in the intended host.
- Final icon: cleaned derivative of the supplied artwork, with the accepted white-background treatment; 1254 × 1254 PNG, 820,950 bytes. Stored once in the canonical skill assets folder.
- Complete final ZIP: built with uvx and inspected. Contains both manifests, SKILL.md, the shared icon and the PDF validator; no private app bindings. Icon visually inspected with its opaque white background.
- ZIP size: 625,932 bytes. SHA-256: `6f52ada194a595b9ee619527ee22e23690c3803b396c85d28f4aa979e4a62178`.
- Verified publisher/domain and applicable platform checks: not completed here.

The distributable archive is published as an asset of [GitHub Release v1.0.0](https://github.com/jrosbot/skills/releases/tag/v1.0.0). [Download pdf-to-markdown-1.0.0.zip](https://github.com/jrosbot/skills/releases/download/v1.0.0/pdf-to-markdown-1.0.0.zip). The release workflow rebuilt the archive and its SHA-256 matches the inspected package above. No OpenAI submission or publication has been performed. Portal validation, identity verification and authorized attestations still apply.
