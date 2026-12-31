# Local transcription model choices

Use existing original-language captions first. Human captions can contain edits, omissions or translation; automatic captions can be wrong. Treat both as transcript evidence, not certified text.

- [Faster-Whisper](https://github.com/SYSTRAN/faster-whisper) defaults to a multilingual `small` checkpoint with CTranslate2 CPU int8. Its runtime is more efficient than the original Whisper implementation at similar decoding settings; it is not inherently a more accurate model. It covers Catalan, Spanish, English and German. Install only in an isolated environment, e.g. `uv run --no-project --with faster-whisper ...`.
- `turbo` (Whisper large-v3-turbo) provides a larger multilingual model with a faster decoder. It may improve accuracy over small, but uses substantially more resources. It is not a guaranteed improvement in every language or noisy recording. On compatible GPU, select CUDA explicitly; otherwise CPU int8. Inspect model output for jargon and segment timing.
- [NVIDIA Parakeet TDT 0.6B v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) is a promising 600M multilingual alternative with word/segment timestamps, including English, Spanish and German, **not Catalan** in its stated language list. It requires a separate compatible runtime (e.g. NVIDIA NeMo). The bundled script does not invoke it automatically. If the user explicitly selects it and the environment can run it, export its timestamped segments to the JSON format below, then use `prepare --captions transcript.json`.

```json
[
  {"start": 0.0, "end": 3.7, "text": "The original spoken words."}
]
```

No specific ASR model is universally better. Evaluate on representative speech with the same language, hardware, transcription settings and a small manually verified reference; compare word errors, timing accuracy, runtime and memory. Do not use a model's output as evidence of its accuracy without verification.
