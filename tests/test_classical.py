import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ai-cryptanalyst"))

from src.cipher_utils.classical import caesar_encrypt


class ClassicalCipherTests(unittest.TestCase):
    def test_caesar_shift_one(self):
        self.assertEqual(caesar_encrypt("ATTACK", 1), "BUUBDL")

    def test_caesar_leaves_spaces(self):
        self.assertEqual(caesar_encrypt("AB CD", 1), "BC DE")


if __name__ == "__main__":
    unittest.main()
