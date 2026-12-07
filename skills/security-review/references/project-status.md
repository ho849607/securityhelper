# SecurityHelper project baseline

Developer-reported baseline as of 2026-12-07; not independently verified by this plugin. Check current sources when possible.

- Public documentation: https://github.com/ho849607/securityhelper
- Validation: https://github.com/ho849607/securityhelper/blob/main/docs/validation.md
- Roadmap: https://github.com/ho849607/securityhelper/blob/main/ROADMAP.md
- Security policy: https://github.com/ho849607/securityhelper/blob/main/SECURITY.md
- Two development copies each reported 84/84 tests passing; 17 modified files reportedly synchronized.
- NAVER Chrome retest reported one cross-origin form as REFERENCE_ONLY. Review UI explains observations, reasons, checks, impact and recommendations.
- Local Qwen3 8B inference on synthetic input reportedly passed the output guard. Latest Chrome-to-Qwen completion was not verified; final extension reload and actual macOS notification display remained unverified.
- Representative false-positive/negative evaluation, independent audit and license/data rights review remained pending. Reported production release decision: NO-GO.
- Qwen/Gemma specialized training and ChatGPT/Dots/Daybreak live integrations are planned or research-stage, not established capabilities.
- Apache-2.0 is a future core license objective subject to rights review. Public repository contains documentation, this Skill and a limited Python research preview; full Core remains unpublished.

## December 7 audit update

- Developer reports 102/102 Python tests passing on a private audit working tree after security hardening, Colab v2 self-check PASS and MCP Inspector status query PASS.
- C investigator ASan/UBSan reportedly passed; LeakSanitizer was unsupported in the tested macOS environment.
- Limited pre-fix Codex Security review reported no reportable attack paths. Independent post-fix re-scan remains NOT_VERIFIED; do not interpret this as zero vulnerabilities.
- Dependency hash locking, package-version semantics, rights review, fresh GPU experiments, remote MCP security and real-environment validation remain pending.
- Private ChatGPT plugin v0.3.0 remains NOT_CONNECTED to live scanning or patch execution.
- Full Core publication, public Codex/ChatGPT plugin release, Personal release and Pro release remain NO-GO. Existing public research preview does not inherit the private working-tree fixes or test count.
