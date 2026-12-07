"""Selected offline helpers from SecurityHelper VNext Qwen OneCell v2.

Research preview, not a complete scanner or security boundary.
ID checks validate syntax only, not advisory authenticity.
"""

import json
import re


def _official_osv_id(value):
    return isinstance(value, str) and bool(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{2,120}', value))


def _normalized_pypi_name(value):
    return re.sub(r'[-_.]+', '-', value).lower()


def _strict_json_loads(raw_str: str):
    def _no_dup_pairs(pairs):
        out = {}
        for k, v in pairs:
            if k in out:
                raise ValueError('duplicate JSON key')
            out[k] = v
        return out

    return json.loads(
        raw_str,
        object_pairs_hook=_no_dup_pairs,
        parse_constant=lambda _c: (_ for _ in ()).throw(ValueError('nonfinite JSON constant')),
    )


def _extract_json_candidate(text: str) -> tuple[str, bool]:
    stripped = text.strip()
    fence_match = re.fullmatch(r'```(?:json)?\s*(\{.*\})\s*```', stripped, flags=re.DOTALL | re.IGNORECASE)
    if fence_match:
        return fence_match.group(1).strip(), True
    return stripped, False
