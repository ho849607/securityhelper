# Roadmap

## Phase 1 — Personal prototype release readiness

December 7, 2026: the private audit working tree reportedly passed 102/102 Python tests after hardening. Release remains NO-GO; prioritize independent post-fix review and dependency hash locking before adding features.

- Complete real-environment validation of browser, native messaging and local inference.
- Confirm desktop notifications and safe fallback behavior.
- Measure false positives, false negatives, response time and resource use on independent evaluation data.
- Complete independent post-fix security and licensing reviews, including dependency locks, distribution rights and remaining runtime tests.
- Prepare reviewed installation and removal instructions.

## Phase 2 — Model research

- Retain a shared security core and optional model selection.
- Compare Qwen and Gemma candidates using the same independently held-out evaluation set.
- Evaluate evidence accuracy, uncertainty handling, structured output reliability and resource requirements.
- Preserve independent output guards and rules-only operation.
- Publish models or adapters only after compatibility, safety and distribution rights checks.

No specialized Gemma training or model release is claimed at this stage.

## Phase 3 — Optional integrations

- Verify the reported personal-computer stdio MCP prototype, then separately validate remote authentication, user isolation, scope approval and cost limits before connecting live ChatGPT/Codex workflows.
- Consider authorized external security review integrations, including Daybreak where access and terms permit.
- Require explicit consent for external data transfers and any separately billed services.
- Keep local operation independent of cloud services.

All integrations above are planned or research-stage unless explicitly verified. They do not imply vendor endorsement or partnership.

## Distribution

The intended approach is an Apache-2.0 core and a free personal edition, with any future managed cloud service separately scoped. Publication depends on release review.
