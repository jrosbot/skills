# skills

Source repository for developing and distributing skills. Skills live in `skills/<name>/`; plugin definitions live in [plugins/](plugins/); packaging tooling lives in [tools/plugin-builder/](tools/plugin-builder/).

Install a skill from another project:

```bash
gh skill install jrosbot/skills convert-pdf-to-markdown
```

Install it for Codex across projects:

```bash
gh skill install jrosbot/skills convert-pdf-to-markdown --agent codex --scope user
```

Install every skill with `--all`, or select another host with `--agent`. Pin a release with `--pin v1.0.1`.

`skills/` is the canonical distributable source. Local `.agents/` and `.claude/` folders are ignored by Git and can hold host-specific installations and configuration while developing; they are not the source catalog.

Build a plugin ZIP:

```bash
uv run --project tools/plugin-builder build-plugin pdf-to-markdown
```

The internal packaging helper can also run through `uvx --from "git+https://github.com/jrosbot/skills.git#subdirectory=tools/plugin-builder" build-plugin pdf-to-markdown`. Plugin ZIPs are distributed as [GitHub Release assets](https://github.com/jrosbot/skills/releases).
