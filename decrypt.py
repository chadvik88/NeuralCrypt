"""Crack a classical cipher from the command line.

The notebooks train neural models and can use a GPU when TensorFlow sees one.
This script does not. It cracks Caesar and short Vigenere keys with letter
frequencies, which is the right tool for those ciphers and does not need CUDA.
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "ai-cryptanalyst"))

from src.cipher_utils.classical import classify_cipher, crack_caesar, crack_vigenere


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Crack a Caesar or short Vigenere ciphertext.")
    parser.add_argument("--input", required=True, help="Ciphertext")
    parser.add_argument("--cipher", choices=["auto", "caesar", "vigenere"], default="auto")
    args = parser.parse_args(argv)
    kind = classify_cipher(args.input) if args.cipher == "auto" else args.cipher
    if args.cipher == "caesar" or (args.cipher == "auto" and kind == "monoalphabetic"):
        plain, shift = crack_caesar(args.input)
        print(f"cipher=caesar shift={shift}")
        print(plain)
        return 0
    plain, key = crack_vigenere(args.input)
    print(f"cipher=vigenere key={key}")
    print(plain)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
