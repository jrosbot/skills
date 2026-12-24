# Convert PDF to Markdown

Download the upload-ready plugin bundle: [pdf-to-markdown-1.0.0.zip](https://github.com/jrosbot/skills/releases/download/v1.0.0/pdf-to-markdown-1.0.0.zip). See [GitHub Release v1.0.0](https://github.com/jrosbot/skills/releases/tag/v1.0.0) for its checksum. Use the named plugin asset, rather than GitHub's automatic source archives.

Convert accessible, text-based PDFs to Markdown with MarkItDown. Requires a compatible command execution environment and either an installed converter or permission to download its Python dependencies. Image-only PDFs can require OCR; this skill does not provide an OCR service.

## Source and packaging

- Canonical skill: [`../../.agents/skills/convert-pdf-to-markdown/SKILL.md`](../../.agents/skills/convert-pdf-to-markdown/SKILL.md).
- Plugin identity: `pdf-to-markdown`, version `1.0.0`.
- Desired publisher: The ducks in a row; the portal's verified identity remains to be checked.
- Availability: all available countries (`publication.countries: []`).
- Payments and purchases: none (`review.commerce: false`).
- No MCP server, external app binding, reviewer credentials or MCP demo recording.

Run from the repository root:

```bash
uv run --project tools/plugin-builder build-plugin pdf-to-markdown
```

The ZIP includes the portable manifest, a synchronized generated compatibility manifest, the original icon and the shared skill. The build refuses missing icons and existing output files. It never uploads or publishes anything.

Until the original icon is available, a clearly named preparation archive can be generated with:

```bash
uv run --project tools/plugin-builder build-plugin pdf-to-markdown --draft
```

Draft mode omits references to missing assets. It does not substitute a different icon or make the package ready for submission.

## Original PDF2MD icon

The icon is a cleaned derivative of the PDF2MD artwork supplied by the creator, using the accepted white-background variant. Attempts to remove the checkerboard introduced edge artifacts; the final asset uses a clean opaque white background. It is a verified 1254 × 1254 RGB PNG (820,950 bytes), stored once at `.agents/skills/convert-pdf-to-markdown/assets/icon.png`. The plugin references the same file at `./skills/convert-pdf-to-markdown/assets/icon.png` inside its ZIP. No second source copy is maintained.

## Publication preparation

The manifest includes the confirmed publisher name, unrestricted country targeting, no-commerce declaration, draft release notes, three review prompts, the selected corporate website and a public contact page.

- Website: <https://www.thediar.com/> (currently redirects to the corporate homepage; dedicated plugin information would improve it).
- Support: <https://www.thediar.com/es/contact/> (page and contact details checked; message delivery not tested).
- Privacy: <https://www.thediar.com/es/legal/>.
- Terms: <https://www.thediar.com/es/legal/>.

The creator selected the same public legal page for both fields. Both values are recorded in the manifest. The page was accessible during preparation; this verifies the destination, not a legal determination about the sufficiency of its content.

The current official submission documentation says skills-only metadata validation does not require all four listing URLs. The earlier preparation workflow asked for all four; do not describe the missing legal URLs as an established skills-only schema error. Complete truthful policy coverage where applicable rather than reusing unrelated pages.

Reference: <https://developers.openai.com/plugins/deploy/submission>.

The complete 1.0.0 ZIP has been built and structurally inspected. Real converter tests pass: text PDF with spaces in file paths, empty PDF, and rejection of malformed PDF before conversion. End-to-end agent behavior in the intended host, verified publisher/domain and applicable platform checks remain separate. ZIP construction validates local structural checks and archive contents, not remote website content, legal sufficiency or approval by OpenAI. The installed plugin has not been updated by this repository save.
