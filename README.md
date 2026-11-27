# 🔐 Password Manager

A local command-line password manager built in Python. One master
password locks all your passwords inside a single encrypted file —
no cloud, no account, everything stays on your own computer.

## ✨ Features

- **One master password** for everything — it is never stored anywhere
- **Argon2id key derivation** — deliberately slow (~0.5s) so password
  guessing is expensive for an attacker
- **AES-256-GCM encryption** — tamper-proof: change one byte of the
  vault file and it will not open
- **Strong password generator** using Python's `secrets` module
  (cryptographically secure, never `random`)
- **7 simple commands** — init, add, get, list, delete, gen,
  change-password
- **Hidden password input** — master password is never shown on screen

## 🛠️ Built With

- Python 3
- [argon2-cffi](https://pypi.org/project/argon2-cffi/) — Argon2id
- [cryptography](https://pypi.org/project/cryptography/) — AES-256-GCM

## 🚀 Getting Started

Install the dependencies:

```
python -m pip install argon2-cffi cryptography
```

Create your vault:

```
python main.py init
```

## 💻 Usage

| Command | What it does |
|---|---|
| `python main.py init` | Create a new vault |
| `python main.py add github` | Add a site password |
| `python main.py get github` | Show a site password |
| `python main.py list` | List saved site names |
| `python main.py delete github` | Delete a site |
| `python main.py gen` | Generate a 16-character password |
| `python main.py gen 20` | Generate a 20-character password |
| `python main.py change-password` | Change the master password |

### Example

```
$ python main.py add github
Master password:
Username: jahid
Site password:
Notes (can be empty):
Saved: github

$ python main.py list
Master password:
github
```

## 🔒 How It Works

1. Your master password + a random 16-byte **salt** go through
   **Argon2id** to produce a 32-byte encryption key.
2. Your passwords (as JSON) are encrypted with **AES-256-GCM** using
   a fresh 12-byte **nonce** on every save.
3. The vault file stores only the salt, nonce, and ciphertext —
   open it in a text editor and you will see no readable passwords.
4. A wrong master password produces the wrong key, and AES-GCM
   rejects it. There is no password stored to compare against.

## 🧪 Tests

Five plain-assert tests cover the key derivation, encrypt/decrypt
round-trip, vault save/load, wrong-password rejection, and the
password generator:

```
python test_password_manager.py
```

## 📁 Project Structure

```
Password_Manager/
├── constants.py              # settings: sizes + Argon2id strength
├── crypto.py                 # Argon2id key + AES-256-GCM encrypt/decrypt
├── vault.py                  # encrypted vault file: save/load, add/get/list/delete
├── generator.py              # strong password generation (secrets)
├── main.py                   # command-line interface
└── test_password_manager.py  # tests
```

## ⚠️ Notes

- `vault.json` contains your encrypted passwords and is **never**
  committed to git (see `.gitignore`).
- If you forget your master password, the vault cannot be opened —
  that is the point of the design.
- This is a learning project, built to understand how real password
  managers work under the hood.

## 📚 What I Learned

- Key derivation with Argon2id (salt, time/memory cost, parallelism)
- Authenticated encryption with AES-256-GCM (nonce + tamper tag)
- Why `secrets` is used instead of `random` for passwords
- Safe file saving on Windows (write to temp file, then replace)
- Writing simple assert-based tests for security-critical code
