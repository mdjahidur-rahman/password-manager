# crypto.py - makes random bytes and turns password into a key

import os 
from argon2 import low_level
import constants
from cryptography.hazmat.primitives.ciphers.aead import AESGCM 


def generate_salt():
    # Make 16 random bytes. Salt is NOT secret - it is saved in the file.
    # Same password + different salt = different key.
    return os.urandom(constants.SALT_LENGTH)


def generate_nonce():
    # Make 12 random bytes. Nonce is used ONCE per scramble.
    # Never reuse the same nonce with the same key.
    return os.urandom(constants.NONCE_LENGTH)


def derive_key(password, salt):
    # Turn master password + salt into a 32-byte key (the real lock key).
    # Slow on purpose (~0.5s) so guessing is expensive.
    # Same password + same salt = same key. Wrong password = wrong key.
    return low_level.hash_secret_raw(
        secret=password.encode("utf-8"),
        salt=salt,  
        time_cost=constants.ARGON2_TIME_COST,  
        memory_cost=constants.ARGON2_MEMORY_COST,  
        parallelism=constants.ARGON2_PARALLELISM,  
        hash_len=constants.KEY_LENGTH,  
        type=low_level.Type.ID,  
        version=19,  
    )

def encrypt(key, plaintext_bytes):
    # Scramble bytes with the key. Fresh nonce every time.
    # Returns (nonce, ciphertext). Both are saved in the file.
    # Ciphertext includes a tamper-check tag at the end.
    nonce = generate_nonce() 
    aesgcm = AESGCM(key)
    ciphertext = aesgcm.encrypt(nonce, plaintext_bytes, None) 
    return nonce, ciphertext


def decrypt(key, nonce, ciphertext):
    # Unscramble bytes. Needs the SAME key + SAME nonce.
    # If key is wrong OR 1 byte was changed -> error, no output.
    aesgcm = AESGCM(key) 
    return aesgcm.decrypt(nonce, ciphertext, None)