## Overview

NeuralCrypt is a state-of-the-art cryptanalysis platform combining deep neural sequence modeling with classical cryptographic heuristics.

It automates:

- Cipher classification  
- Hybrid neural + rule-based plaintext recovery  

Designed for robustness, scalability, and interpretability, NeuralCrypt deciphers complex ciphers efficiently.

## Key Features

### Probabilistic Dataset Augmentation
- Simulates encryption schemes with variable key lengths, cipher parameters, and noise models  
- Generates large-scale labeled corpora for robust training  

### Neural Cipher Classification
- Convolutional + BiLSTM networks capture sequential dependencies in ciphertext embeddings  
- Discriminates substitution, transposition, and polyalphabetic ciphers  

### Sequence-to-Sequence Decryption
- Encoder-decoder with attention approximates ciphertext to plaintext mappings  
- Optimized with cross-entropy, teacher forcing, and scheduled sampling  

### Optimized Training & Inference
- CPU-efficient batch loaders, memory management, and vectorized tensor operations  
- Implemented with PyTorch and NumPy  

### Evaluation Metrics
- Decryption accuracy  
- Normalized edit distance  
- BLEU scores  
- Confusion matrices  

## Architecture

      Ciphertext Input
              │
              ▼
     +-----------------+
     | Cipher Embedding |
     +-----------------+
              │
              ▼
    +--------------------------+
    | Convolutional Layers     |
    +--------------------------+
              │
              ▼
     +-----------------+
     | BiLSTM Encoder  |
     +-----------------+
              │
              ▼
      +----------------------+
      | Cipher Classification|
      +----------------------+
              │
              ▼
      +-----------------------------+
      | Encoder-Decoder w/Attention|
      +-----------------------------+
              │
              ▼
      +-----------------------------+
      | Predicted Plaintext Output |
      +-----------------------------+
              │
              ▼
       +-------------------------------------+
       |Hybrid Neural + Rule-Based Inference|
       +-------------------------------------+


## Attention Visualization

The attention mechanism shows which parts of the ciphertext the model focuses on when predicting plaintext. Example:

Ciphertext: LXFOP VEFRNHR
Predicted: ATTACK AT DAWN

Mapping Attention Weights (0-9 scale):
```
L -> A ████████ 8
X -> T ██████ 6
F -> T ███████ 7
O -> A ████████ 8
P -> C ██████ 6
V -> K ██████ 6
E -> A ███ 3
F -> T █████ 5
R -> D ███████ 7
N -> A ██████ 6
H -> W █████ 5
R -> N ███████ 7
```

This gives insight into how the model assigns importance to each ciphertext character during decryption.  

## Sample Screenshots (Real data ones are proprietary)

<p align="center">
  <img src="images/neurl2.png" width="450"/>
  <img src="images/neurl.png" width="450"/>
</p>

## What to run

Training and evaluation live in the notebooks, not in root-level scripts. Open them from `ai-cryptanalyst` so `src.cipher_utils` imports.

```bash
git clone https://github.com/chadvik88/NeuralCrypt.git
cd NeuralCrypt
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
pip install -r requirements.txt
cd ai-cryptanalyst
jupyter notebook notebooks/01_data_generation.ipynb
```

| Notebook | What it does |
| --- | --- |
| `notebooks/01_data_generation.ipynb` | Builds the cipher corpus with `src/cipher_utils/classical.py` |
| `notebooks/02_cipher_classifier.ipynb` | Trains the cipher classifier |
| `notebooks/03_decryptor_models.ipynb` | Trains the decryptor and prints edit-distance and WER |

Classical cracking does not need the notebooks:

```bash
python decrypt.py --input "QEB NRFZH YOLTK CLU GRJMP LSBO QEB IXWV"
python train_classifier.py
```

`decrypt.py` cracks a Caesar cipher or a short Vigenere key from English letter frequencies. `train_classifier.py` prints the accuracy of an index-of-coincidence classifier on synthetic Caesar and Vigenere text. The neural notebooks are still the GPU path: TensorFlow uses CUDA when a GPU is visible.

`ai-cryptanalyst/requirements.txt` is a full environment freeze from the machine that trained the notebooks. `requirements.txt` at the repo root is the short list the notebooks import.

## Evaluation

`03_decryptor_models.ipynb` prints word error rate (`jiwer`) and edit distance. Re-run that notebook for the numbers. This repository does not ship a separate evaluation script.
