# Mnemonic Protector (助记词保护器)

This tool converts your 12 or 24-word English BIP-39 mnemonic phrase into a unique set of Chinese characters that only you can decipher, enhancing its security.

## First-time Setup & Usage

1.  **Generate Your Password Table**
    - Run the `mnemonic_protector.py` script (`py mnemonic_protector.py` in your terminal).
    - Select option `1` and press Enter.
    - The script will generate a `password_table.csv` file. **This file is your unique secret key.** Encrypt it, back it up securely, and never share it with anyone!

2.  **Encrypt Your Mnemonic**
    - Run the script again and select option `2`.
    - Enter your 12 or 24 English words, separated by spaces.
    - The script will output a sequence of Chinese characters. This is your encrypted mnemonic. Write it down on paper and store it in a safe place.

3.  **Decrypt Your Mnemonic**
    - When you need to recover your original mnemonic, run the script and select option `3`.
    - Enter the Chinese characters you wrote down.
    - The script will restore it to the original English words.

## ⚠️ Security Warning

- The `password_table.csv` file is the **only** credential to recover your assets. Its importance is equivalent to your original mnemonic phrase. Encrypt it and back it up offline.
- Do not save the converted Chinese mnemonic as a screenshot or in any digital format. Handwriting is recommended.
