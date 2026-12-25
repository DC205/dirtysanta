import unittest
from unittest.mock import patch

from dirtysanta import get_names


class GetNamesTest(unittest.TestCase):
    def test_repeated_name_is_rejected(self):
        with patch("builtins.input", side_effect=["Chris", "Chris", "Chris B", "done"]):
            self.assertEqual(get_names(), ["Chris", "Chris B"])


if __name__ == "__main__":
    unittest.main()
