# skills

Reusable skills in `.agents/skills/` and versioned [plugins](plugins/).

Build a plugin ZIP with `uv run --project tools/plugin-builder build-plugin pdf-to-markdown`.

Standalone packaging tool: [`tools/plugin-builder/`](tools/plugin-builder/). It can also be run with `uvx --from "git+https://github.com/jrosbot/skills.git#subdirectory=tools/plugin-builder" build-plugin pdf-to-markdown`.
