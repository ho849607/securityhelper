# Development validation

**Status date:** December 7, 2026  
**Release decision:** NO-GO for production/public software distribution.

The following summarizes developer-reported testing of local working copies. The public repository contains a limited research preview, not the corresponding full implementation or 102-test suite.

| Check | Reported status |
| --- | --- |
| Private audit working tree — Python tests (Dec 7) | 102/102 passed (developer-reported) |
| Colab v2 self-check (Dec 7) | PASS (developer-reported; not fresh GPU inference) |
| MCP Inspector status query (Dec 7) | PASS (developer-reported; not remote ChatGPT connectivity) |
| C investigator ASan/UBSan (Dec 7) | PASS (developer-reported); LeakSanitizer unsupported in tested macOS environment |
| Pre-fix snapshot Codex Security review | Limited scope; no reportable attack paths; not proof of no vulnerabilities |
| Independent post-fix re-scan | NOT_VERIFIED |
| Automated regression tests (Codex working copy, Dec 6) | 84/84 passed |
| Automated regression tests (Antigravity working copy) | 84/84 passed |
| Updated review explanation UI | Implemented |
| Cross-origin form alone classified as informational on NAVER | Observed in Chrome |
| Native messaging read-only connection | Observed |
| Qwen3 8B local inference and output guard | Passed with synthetic signals |
| Two-minute notification deduplication | Automated test passed |
| Final detector revision in installed Chrome extension | Pending reload and revalidation |
| Final Chrome-to-Qwen response for the latest revision | Not verified |
| Actual macOS notification display | Not verified |
| Representative false-positive and false-negative evaluation | Pending |
| Independent security audit | Pending |
| Source, dependency and training-data rights review | Pending |

Automated tests are not evidence of perfect security or detection accuracy. No representative real-world sensitivity or specificity figures are available yet.

## Release gates

1. Verify the final installed browser extension and local inference path.
2. Verify actual desktop notifications and failure handling.
3. Evaluate independent benign and risky test cases and report limitations.
4. Complete security, privacy, dependency and licensing reviews.
5. Review the exact files intended for publication for credentials, personal data and distribution rights.

## December 7 audit update

The developer reports security hardening of advisory evidence validation, input validation, native messaging, archive handling, browser policy, model revision selection and output retention. These changes remain in a private working tree; this update does not publish their implementation or private audit artifacts.

Remaining gates include reproducible dependency and wheel hash locking, full package-version semantics, training-data and distribution rights, fresh GPU tests, remote MCP authentication and user isolation, cost controls, and real browser/operating-environment validation. The research-only fallback model remains excluded from product/publication candidates pending rights review.

| Release target | Decision |
| --- | --- |
| Full Core source publication | NO-GO |
| Public Codex plugin | NO-GO |
| Public ChatGPT plugin | NO-GO |
| Personal product | NO-GO |
| Pro service | NO-GO |

Existing public research helpers are a separate preview and do not inherit the private audit's test results or fixes. The private ChatGPT v0.3.0 review plugin remains NOT_CONNECTED to a live scanner or patch executor.
