import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ai-cryptanalyst"))

from src.cipher_utils.classical import (
    caesar_encrypt,
    classification_accuracy,
    classify_cipher,
    crack_caesar,
    crack_vigenere,
    vigenere_encrypt,
)

SOURCE = (
    "THE PRICE OF A LIMIT ORDER BOOK IS FORMED WHEN BIDS AND ASKS "
    "ARE MATCHED BY PRICE AND THEN BY TIME ACROSS TRADERS WHO ARRIVE "
    "AT RANDOM AND REVISE THEIR QUOTES AS INVENTORY CHANGES"
)


class ClassicalCipherTests(unittest.TestCase):
    def test_caesar_shift_one(self):
        self.assertEqual(caesar_encrypt("ATTACK", 1), "BUUBDL")

    def test_caesar_leaves_spaces(self):
        self.assertEqual(caesar_encrypt("AB CD", 1), "BC DE")

    def test_crack_caesar_recovers_english(self):
        cipher = caesar_encrypt(SOURCE, 7)
        plain, shift = crack_caesar(cipher)
        self.assertEqual(shift, 7)
        self.assertIn("LIMIT ORDER BOOK", plain)
        self.assertEqual(classify_cipher(cipher), "monoalphabetic")

    def test_crack_vigenere_recovers_the_key(self):
        cipher = vigenere_encrypt(SOURCE, "KEY")
        plain, key = crack_vigenere(cipher)
        self.assertEqual(key, "KEY")
        self.assertIn("LIMIT ORDER BOOK", plain)
        self.assertEqual(classify_cipher(cipher), "polyalphabetic")

    def test_classifier_beats_a_coin_flip(self):
        self.assertGreater(classification_accuracy(), 0.8)


if __name__ == "__main__":
    unittest.main()
