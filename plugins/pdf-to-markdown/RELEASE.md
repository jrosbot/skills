# Convert PDF to Markdown 1.0.0

## Draft release notes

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
- Original PDF2MD icon: blocked; source images remain unavailable to the preparation environment. Add the approved PNG to `.agents/skills/convert-pdf-to-markdown/assets/icon.png`.
- Complete final ZIP, icon contrast and exact archive inspection: pending original icon.
- Verified publisher/domain and applicable platform checks: not completed here.

Do not tag or publish this version as ready until the icon is present and the complete ZIP is built and inspected. No GitHub Release or OpenAI submission has been created by these preparation files.
