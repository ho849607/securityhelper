import unittest
from input_helpers import (
    _official_osv_id, _normalized_pypi_name,
    _strict_json_loads, _extract_json_candidate,
)


class InputHelperTests(unittest.TestCase):
    def test_package_normalization(self):
        self.assertEqual(_normalized_pypi_name('Demo_Pkg.Name'), 'demo-pkg-name')

    def test_id_shape(self):
        self.assertTrue(_official_osv_id('TEST-DEMO-001'))
        self.assertFalse(_official_osv_id('../demo'))
        self.assertFalse(_official_osv_id(None))

    def test_valid_json(self):
        self.assertEqual(_strict_json_loads('{"ok": true}'), {'ok': True})

    def test_duplicate_key(self):
        with self.assertRaises(ValueError):
            _strict_json_loads('{"a": 1, "a": 2}')

    def test_nested_duplicate_key(self):
        with self.assertRaises(ValueError):
            _strict_json_loads('{"nested": {"a": 1, "a": 2}}')

    def test_nonfinite_constants(self):
        for value in ('NaN', 'Infinity', '-Infinity'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                _strict_json_loads(value)

    def test_malformed_json(self):
        with self.assertRaises(ValueError):
            _strict_json_loads('{')

    def test_fenced_json(self):
        self.assertEqual(_extract_json_candidate('```json\n{"ok": true}\n```'), ('{"ok": true}', True))

    def test_plain_json(self):
        self.assertEqual(_extract_json_candidate('  {}  '), ('{}', False))

    def test_extra_text_is_not_stripped(self):
        text = 'prefix {}'
        self.assertEqual(_extract_json_candidate(text), (text, False))


if __name__ == '__main__':
    unittest.main()
