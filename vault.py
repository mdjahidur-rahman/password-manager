# vault.py - save and load the locked vault file (vault.json)

import base64  # bytes <-> text, because JSON can only hold text
import json  # read/write JSON text
import os  # os.replace for safe save
import constants  # fixed numbers
import crypto  # our lock + scramble functions

def _b64e(data_bytes):
    return base64.b64encode(data_bytes).decode("utf-8")

def _b64d(data_text):
    return base64.b64decode(data_text.encode("utf-8"))

def create_vault(password):
    salt = crypto.generate_salt()
    entries = {}

    return salt, entries

def save_vault(path, password, salt, entries):
    # Lock entries and write them to path (vault.json).
    # Safe save: write temp file first, then replace. No half-written file.
    key = crypto.derive_key(password, salt)  
    plain_bytes = json.dumps(entries).encode("utf-8")  
    nonce, ciphertext = crypto.encrypt(key, plain_bytes)  
    envelope = {
        "version": constants.VAULT_VERSION,
        "kdf": {
            "salt": _b64e(salt),
            "time_cost": constants.ARGON2_TIME_COST,
            "memory_cost": constants.ARGON2_MEMORY_COST,
            "parallelism": constants.ARGON2_PARALLELISM,
        },
        "cipher": {
            "nonce": _b64e(nonce),
            "ciphertext": _b64e(ciphertext),
        },
    }
    tmp_path = path + ".tmp"  
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(envelope, f, indent=2)  
    os.replace(tmp_path, path)  


def load_vault(path, password):
    # Unlock the file. Returns (salt, entries).
    # Wrong password or changed file -> error (InvalidTag). That is correct.
    with open(path, "r", encoding="utf-8") as f:
        envelope = json.load(f)  
    salt = _b64d(envelope["kdf"]["salt"])  
    nonce = _b64d(envelope["cipher"]["nonce"])
    ciphertext = _b64d(envelope["cipher"]["ciphertext"])
    key = crypto.derive_key(password, salt)  
    plain_bytes = crypto.decrypt(key, nonce, ciphertext)  
    entries = json.loads(plain_bytes.decode("utf-8"))  
    return salt, entries


def add_entry(entries, site, username, password, notes=""):
    entries[site] = {
        "username" : username,
        "password" : password,
        "notes" : notes,
    }

def get_entry(entries, site):
    return entries.get(site)

def list_sites(entries):
    return sorted(entries.keys())

def delete_entry(entries, site):
    if site in entries:
        del entries[site]
        return True
    return False
