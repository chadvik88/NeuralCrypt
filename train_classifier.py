"""Print the accuracy of the index-of-coincidence cipher classifier.

This is a measured number on synthetic Caesar and Vigenere text, not a saved
table. The neural notebooks under ai-cryptanalyst/notebooks are separate.
TensorFlow will use a CUDA GPU for those notebooks when one is visible.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "ai-cryptanalyst"))

from src.cipher_utils.classical import classification_accuracy


def main() -> int:
    accuracy = classification_accuracy()
    print(f"monoalphabetic vs polyalphabetic accuracy={accuracy:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
