'''
Salt 16 = 16 random bytes mixed with your password. Stored in file, not secret. Makes each vault different.
Nonce 12 = 12 random bytes, used once per scramble. Never reuse.
Key 32 = 32-byte key (256 bits) for AES-256.
Argon2id 3 / 65536 / 4 = 3 passes, 64 MB memory, 4 threads. Slow on purpose (~0.5s) so guessing is expensive.
Version 1 = file format version, for future upgrades.
'''

# Fixed numbers used by the whole project

SALT_LENGTH = 16
NONCE_LENGTH = 12
KEY_LENGTH = 32

ARGON2_TIME_COST = 3
ARGON2_MEMORY_COST = 65536
ARGON2_PARALLELISM = 4

VAULT_VERSION = 1
VAULT_FILENAME = "vault.json"