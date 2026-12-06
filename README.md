# SecurityHelper

**Local-first AI security assistant for browsers and personal systems.**

SecurityHelper is an experimental defensive security project designed to make security findings understandable and actionable while keeping users in control. Its approach combines deterministic security checks, evidence-based vulnerability review and optional local language models.

> **Development preview — not a production security product.** This repository currently contains public project documentation. The implementation is undergoing release review; source code and installable packages have not yet been published.

## Project capabilities

- User-initiated Chrome page analysis for suspicious browser and form signals.
- Read-only local security analysis through a native messaging bridge.
- Software vulnerability review using public OSV advisory information.
- Optional local AI explanations with Qwen3 8B through Ollama and independent output validation.
- Explainable findings: observed evidence, reason for review, what to check, potential impact and recommended next steps.
- Distinct risk, suspected-signal and informational classifications to reduce unnecessary warnings.

The project prioritizes local processing, minimal permissions and user-controlled actions. It does not aim to automatically exploit vulnerabilities or patch systems.

## Architecture

```text
Chrome extension / local inspection
              |
      Read-only security core
              |
    Rules + evidence verification
              |
 Optional local model explanation
              |
       Independent output guard
              |
       Findings and user review
```

The prototype uses Python, JavaScript and experimental native C components. Local AI is optional; security decisions should not rely solely on model output.

## Development status

As reported by the development team on December 6, 2026, both local development copies passed 84 of 84 automated tests. A real Chrome check of NAVER demonstrated informational classification of a cross-origin form alone, and local Qwen inference was exercised separately. These are developer-reported results, not an independent audit or a measurement of real-world detection accuracy.

See [validation status](docs/validation.md) for the remaining checks and [roadmap](ROADMAP.md) for planned work.

## Roadmap

- Complete browser-to-model and macOS notification verification.
- Independent security and dependency review.
- Compare Qwen and Gemma security-specialized model candidates.
- Explore optional MCP integrations with ChatGPT and Codex, and authorized external security review services.

## Release and licensing

The intended license for the future SecurityHelper Core source release is Apache-2.0, subject to source, dependency and dataset rights review. This preview does not distribute model weights or claim third-party licensing clearance.

No production release is available yet. SecurityHelper is not a guarantee that a website or device is safe. See [security policy](SECURITY.md).

## Maintainer

[@ho849607](https://github.com/ho849607)
