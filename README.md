# Encryption Program

A command-line substitution cipher written in Python for learning how basic encryption works. At startup it builds a shuffled key from letters, digits, punctuation, and the space character, then maps each character in your text to its counterpart in the key.

## Requirements

- Python 3

## Run

```bash
python encryption.py
```

## Usage

Pick an option from the menu:

1. Encrypt - enter plain text and the program prints the encrypted text.
2. Decrypt - enter encrypted text and the program prints the original text.
3. Exit - closes the program.

## Notes

The key is generated randomly every time the program starts and is not saved. That means text must be decrypted in the same session it was encrypted; restarting the program produces a new key and the old ciphertext can no longer be decoded. This is a learning exercise, not secure encryption.
