# Engineering & Architecture Guardrails

1. **Don't Reinvent the Wheel:** Always inspect `package.json`, `composer.json`, or `requirements.txt` first. Leverage existing installed libraries and standard framework utilities instead of writing custom helpers from scratch.
2. **Minimal Diffs:** Modify only the files strictly necessary to solve the issue. Do not refactor unrelated modules.
3. **Production-Ready Security:** Never hardcode credentials or API keys, validate all external inputs, and handle edge cases cleanly.
4. **No Placeholder Code:** Never leave `// TODO` or incomplete mock stubs unless explicitly requested.
