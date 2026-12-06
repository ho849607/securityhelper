# Development validation

**Status date:** December 6, 2026  
**Release decision:** NO-GO for production/public software distribution.

The following summarizes developer-reported testing of local working copies. This public documentation repository does not yet contain the corresponding implementation or reproducible test suite.

| Check | Reported status |
| --- | --- |
| Automated regression tests (Codex working copy) | 84/84 passed |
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
