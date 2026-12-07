# Public research source preview

Four helper functions extracted from the user's previously supplied `SecurityHelper_VNext_Qwen_OneCell_v2.ipynb` (original function bodies unchanged; imports and module docstring added). The tests were newly authored for this extract. This is not the full Personal PC scanner, Chrome extension, model, or MCP server.

## Contents

- `input_helpers.py`: package-name normalization, advisory identifier syntax check, JSON candidate extraction, and JSON duplicate-key / nonstandard constant rejection.
- `test_input_helpers.py`: ten offline unit tests.

## Run

Python 3.10+; standard library only. From this directory:

```sh
python -m unittest -v
```

December 7, 2026: 10/10 unit tests and Python compilation passed in an isolated development environment. Manual review of the extracted files found no embedded credentials, personal records, network requests, process execution, or external dependencies. This is a limited review, not an independent security audit. No model downloads or inference were performed.

## Limitations

Identifier syntax is not advisory verification. JSON parsing is not schema validation; callers must enforce size, nesting, type and numeric-range limits (including non-finite values from exponent overflow). The extract is not a standalone security boundary and must not be exposed directly as an untrusted public endpoint. No production readiness or real-world detection accuracy is claimed.

The original notebook, model weights, private working tree, full detection rules and raw evaluation data are not distributed here. The planned Apache-2.0 license remains subject to rights review; publication of this subset does not assert a license grant for the full product.
