# SecurityHelper

**Your personal AI security engineer — designed for installation on your personal computer.**

SecurityHelper is an experimental defensive security project designed to make security findings understandable and actionable while keeping users in control. Its approach combines deterministic security checks, evidence-based vulnerability review and optional local language models.

> **Development preview — not a production security product.** This repository contains project documentation, a review Skill and a limited research source preview. The full implementation and installable packages are still undergoing release review.

## Public source preview

See [research/preview](research/preview/) for four offline input-handling helpers extracted from the Qwen research notebook, with ten new passing unit tests. The preview is not the full scanner or a production security boundary. The [review Skill](skills/security-review/) is also available.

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

As of December 7, 2026, the developer reports 102/102 Python tests passing on a private audit working tree following security hardening. A Colab v2 self-check and MCP Inspector status query also reportedly passed. The earlier December 6 baseline was 84/84 tests in each development copy.

The 102-test result applies to the private audit working tree, not the public research preview. A limited Codex Security review of the pre-fix snapshot reported no reportable attack paths; this is not a clean security certification. Independent post-fix review, dependency and distribution-rights checks, and real-environment validation are pending. **Full Core publication and all public product/plugin releases remain NO-GO.** The private ChatGPT review plugin is v0.3.0; live scanning and patch execution are not connected.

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
