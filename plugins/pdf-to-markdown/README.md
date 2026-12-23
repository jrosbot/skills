# Convert PDF to Markdown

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

Reuse the existing PDF2MD artwork. Prefer its transparent PNG version if its foreground remains legible on light and dark backgrounds; a white-background version is an alternative if contrast requires it. Both saved source images were reported as 1254 × 1254 PNGs under 5 MiB. Binary transfer failed with DNS errors, so transparency and visual contrast have not yet been inspected and no final source image has been selected or committed. Keep the selected original only at `.agents/skills/convert-pdf-to-markdown/assets/icon.png`. The manifest points to `./skills/convert-pdf-to-markdown/assets/icon.png` inside the ZIP. The builder reuses the asset already copied from the skill, so neither the repository nor the archive needs a second icon copy.

## Publication preparation

The manifest includes the confirmed publisher name, unrestricted country targeting, no-commerce declaration, draft release notes, three review prompts, the selected corporate website and a public contact page.

- Website: <https://www.thediar.com/> (currently redirects to the corporate homepage; dedicated plugin information would improve it).
- Support: <https://www.thediar.com/es/contact/> (page and contact details checked; message delivery not tested).
- Privacy: <https://www.thediar.com/es/legal/>.
- Terms: <https://www.thediar.com/es/legal/>.

The creator selected the same public legal page for both fields. Both values are recorded in the manifest. The page was accessible during preparation; this verifies the destination, not a legal determination about the sufficiency of its content.

The current official submission documentation says skills-only metadata validation does not require all four listing URLs. The earlier preparation workflow asked for all four; do not describe the missing legal URLs as an established skills-only schema error. Complete truthful policy coverage where applicable rather than reusing unrelated pages.

Reference: <https://developers.openai.com/plugins/deploy/submission>.

Still pending: original icon transfer and contrast check; real conversion testing in the intended host; verified publisher/domain and any portal checks that apply. ZIP construction validates local structural checks and archive contents, not remote website content, legal sufficiency or approval by OpenAI. The installed plugin has not been updated by this repository save.
