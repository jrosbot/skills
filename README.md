# Skills

Agent skills from The ducks in a row for everyday tasks.

## Available skills

| Skill | What it does |
| --- | --- |
| [Convert PDF to Markdown](skills/convert-pdf-to-markdown/SKILL.md) | Converts a text-based PDF into a Markdown file. |
| [Video to Visual Guide](skills/video-to-visual-guide/SKILL.md) | Turns an authorized spoken video into a standalone HTML timeline with captions, key moments and real frames. |
| [Record Plugin Demo](skills/record-plugin-demo/SKILL.md) | Records a real plugin demo for review and uploads the video only after you approve it. |

## Install a skill into your project

With GitHub CLI and its `gh skill` command:

```bash
gh skill install jrosbot/skills convert-pdf-to-markdown@main
```

These examples install the current source from `main`.

To make the skill available to Codex across your projects:

```bash
gh skill install jrosbot/skills convert-pdf-to-markdown@main --agent codex --scope user
```

Choose another supported agent with `--agent`, or use `--all` to install every available skill.

## Use a skill

Ask your agent to convert a PDF it can access:

> Convert this PDF to Markdown and save the result as notes.md.

Convert PDF to Markdown requires a compatible code execution environment with [uv](https://docs.astral.sh/uv/). Its conversion dependencies are installed in isolated environments when needed, subject to your environment's network and installation permissions. Scanned or image-only PDFs may require OCR.

Video to Visual Guide needs Python, FFmpeg and ffprobe; authorized YouTube acquisition uses yt-dlp and local transcription uses optional Faster-Whisper. Install it with `gh skill install jrosbot/skills video-to-visual-guide@main`. For example:

> Turn this video I am authorized to process into a standalone HTML guide with minute-by-minute transcript, key moments and screenshots.

## Plugin downloads

For a ZIP you can upload to OpenAI Platform, see the [plugin downloads](plugins/). Download the named plugin ZIP asset from a release.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) to develop skills, run checks or prepare plugin releases.
