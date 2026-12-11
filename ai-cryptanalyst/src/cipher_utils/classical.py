# src/cipher_utils/classical.py

from collections import Counter

# English letter frequencies, used to score a Caesar or Vigenere candidate.
_ENGLISH = {
    "A": 0.08167, "B": 0.01492, "C": 0.02782, "D": 0.04253, "E": 0.12702,
    "F": 0.02228, "G": 0.02015, "H": 0.06094, "I": 0.06966, "J": 0.00153,
    "K": 0.00772, "L": 0.04025, "M": 0.02406, "N": 0.06749, "O": 0.07507,
    "P": 0.01929, "Q": 0.00095, "R": 0.05987, "S": 0.06327, "T": 0.09056,
    "U": 0.02758, "V": 0.00978, "W": 0.02360, "X": 0.00150, "Y": 0.01974,
    "Z": 0.00074,
}


def caesar_encrypt(text, shift):
    result = []
    for char in text.upper():
        if char.isalpha():
            result.append(chr((ord(char) - 65 + shift) % 26 + 65))
        else:
            result.append(char)
    return ''.join(result)

def vigenere_encrypt(text, key):
    text = text.upper()
    key = "".join(char for char in key.upper() if char.isalpha())
    if not key:
        return text
    result = []
    key_index = 0
    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 65
            result.append(chr((ord(char) - 65 + shift) % 26 + 65))
            key_index += 1
        else:
            result.append(char)
    return "".join(result)

def rail_fence_encrypt(text, num_rails):
    if num_rails == 1:
        return text
    rail = ['' for _ in range(num_rails)]
    direction = False
    row = 0
    for char in text:
        rail[row] += char
        if row == 0 or row == num_rails - 1:
            direction = not direction
        row += 1 if direction else -1
    return ''.join(rail)

def columnar_transposition_encrypt(text, key):
    text = text.replace(" ", "")
    n_cols = len(key)
    sorted_key = sorted(list(enumerate(key)), key=lambda x: x[1])
    columns = ['' for _ in range(n_cols)]

    for idx, char in enumerate(text):
        col = idx % n_cols
        columns[col] += char

    cipher_text = ''
    for i, _ in sorted_key:
        cipher_text += columns[i]
    return cipher_text


def _letters(text):
    return [char for char in text.upper() if char.isalpha()]


def index_of_coincidence(text):
    letters = _letters(text)
    count = len(letters)
    if count < 2:
        return 0.0
    counts = Counter(letters)
    return sum(value * (value - 1) for value in counts.values()) / (count * (count - 1))


def english_chi_squared(text):
    letters = _letters(text)
    count = len(letters)
    if count == 0:
        return float("inf")
    counts = Counter(letters)
    score = 0.0
    for char, probability in _ENGLISH.items():
        expected = probability * count
        score += (counts.get(char, 0) - expected) ** 2 / expected
    return score


def crack_caesar(text):
    """Return (plaintext, shift) for the Caesar shift that looks most like English."""
    best_shift = 0
    best_score = float("inf")
    best_plain = text
    for shift in range(26):
        plain = caesar_encrypt(text, (26 - shift) % 26)
        score = english_chi_squared(plain)
        if score < best_score:
            best_shift = shift
            best_score = score
            best_plain = plain
    return best_plain, best_shift


def crack_vigenere(text, max_key_length=6):
    """Crack a short Vigenere key by treating each column as a Caesar cipher.

    Returns (plaintext, key). Key length 1 is a Caesar cipher.
    """
    letters_only = "".join(_letters(text))
    best = None
    for length in range(1, max_key_length + 1):
        columns = [letters_only[index::length] for index in range(length)]
        if any(len(column) < 8 for column in columns):
            continue
        shifts = []
        score = 0.0
        for column in columns:
            plain, shift = crack_caesar(column)
            shifts.append(shift)
            score += english_chi_squared(plain)
        if best is None or score < best[0]:
            best = (score, shifts)
    if best is None:
        plain, shift = crack_caesar(text)
        return plain, chr(65 + shift)
    shifts = best[1]
    key = "".join(chr(65 + shift) for shift in shifts)
    return vigenere_decrypt(text, key), key


def vigenere_decrypt(text, key):
    text_upper = text.upper()
    key = "".join(char for char in key.upper() if char.isalpha())
    if not key:
        return text_upper
    result = []
    key_index = 0
    for char in text_upper:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 65
            result.append(chr((ord(char) - 65 - shift) % 26 + 65))
            key_index += 1
        else:
            result.append(char)
    return "".join(result)


def classify_cipher(text):
    """Label ciphertext as monoalphabetic or polyalphabetic from the index of coincidence.

    A Caesar cipher and a transposition both keep English letter frequencies, so
    both are reported as monoalphabetic. A Vigenere key longer than one letter
    flattens the frequencies.
    """
    if index_of_coincidence(text) >= 0.055:
        return "monoalphabetic"
    return "polyalphabetic"


def classification_accuracy(samples=40, seed=0):
    """Score the IOC classifier on synthetic Caesar and Vigenere ciphertext."""
    import random

    source = (
        "THE PRICE OF A LIMIT ORDER BOOK IS FORMED WHEN BIDS AND ASKS "
        "ARE MATCHED BY PRICE AND THEN BY TIME ACROSS TRADERS WHO ARRIVE "
        "AT RANDOM AND REVISE THEIR QUOTES AS INVENTORY CHANGES"
    )
    rng = random.Random(seed)
    correct = 0
    for index in range(samples):
        if index % 2 == 0:
            cipher = caesar_encrypt(source, rng.randint(1, 25))
            expected = "monoalphabetic"
        else:
            cipher = vigenere_encrypt(source, rng.choice(["KEY", "CODE", "QUIZ"]))
            expected = "polyalphabetic"
        if classify_cipher(cipher) == expected:
            correct += 1
    return correct / samples
