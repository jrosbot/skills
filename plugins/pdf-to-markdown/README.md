# Convert PDF to Markdown

Convert a text-based PDF into a Markdown file you can save and edit.

## Download the plugin

[pdf-to-markdown-1.0.0.zip](https://github.com/jrosbot/skills/releases/download/v1.0.0/pdf-to-markdown-1.0.0.zip)

Download this asset to upload the plugin to OpenAI Platform. The [release page](https://github.com/jrosbot/skills/releases/tag/v1.0.0) includes its checksum. Platform submission and publication are separate steps.

## Install the standalone skill

You can also install the skill into your own agent environment:

```bash
gh skill install jrosbot/skills convert-pdf-to-markdown@main
```

For Codex across projects:

```bash
gh skill install jrosbot/skills convert-pdf-to-markdown@main --agent codex --scope user
```

The commands above use the current skill source from `main`.

## Use

Give your agent access to the PDF and ask:

> Convert this PDF to Markdown.

Or choose the output filename:

> Convert this PDF to Markdown and save it as notes.md.

The skill checks the input, preserves existing output files and verifies that text was extracted before reporting success.

## Requirements and limitations

- A compatible code execution environment with uv, plus permission to install conversion dependencies when needed.
- Text-based PDFs. Scanned or image-only documents may require OCR.
- Extracted Markdown may not reproduce the PDF's exact visual layout.
- No separate PDF2MD service account or payment is required.

## Support

[Contact The ducks in a row](https://www.thediar.com/es/contact/) · [Privacy and terms](https://www.thediar.com/es/legal/)

For repository development and packaging, see [CONTRIBUTING.md](../../CONTRIBUTING.md).
