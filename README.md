# skills

Source repository for developing and distributing skills. Skills live in `skills/<name>/`; plugin definitions live in [plugins/](plugins/); packaging tooling lives in [tools/plugin-builder/](tools/plugin-builder/).

Install a skill into your project:

```bash
gh skill install jrosbot/skills convert-pdf-to-markdown@main
```

Install it for Codex across projects:

```bash
gh skill install jrosbot/skills convert-pdf-to-markdown@main --agent codex --scope user
```

Install every skill with `--all`, or select another host with `--agent`. After release 1.0.1 is published, omit `@main` to use the latest release, or pin it with `--pin v1.0.1`. Version 1.0.0 used the older hidden source layout.

`skills/` is the canonical distributable source. You can add `.agents/` and `.claude/` to your project's `.gitignore` if you want to keep local skill installations and host-specific configuration out of version control.

Build a plugin ZIP:

```bash
uv run --project tools/plugin-builder build-plugin pdf-to-markdown
```

The internal packaging helper can also run through `uvx --from "git+https://github.com/jrosbot/skills.git#subdirectory=tools/plugin-builder" build-plugin pdf-to-markdown`. Plugin ZIPs are distributed as [GitHub Release assets](https://github.com/jrosbot/skills/releases).
