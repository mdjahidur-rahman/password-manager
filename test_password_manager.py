import os
import crypto
import vault
import generator

def test_key():

    salt = crypto.generate_salt()
    key1 = crypto.derive_key("test123", salt)
    key2 = crypto.derive_key("test123", salt)
    key3 = crypto.derive_key("test", salt)

    assert len(key1) == 32
    assert key1 == key2
    assert key2 != key3

    print("test_key passed")

def test_encrypt():
    salt = crypto.generate_salt()
    key = crypto.derive_key("test", salt)
    nonce, ciphertext = crypto.encrypt(key, b"hello")
    assert crypto.decrypt(key, nonce, ciphertext) == b"hello"
    print("enrypt_passed")

def test_vault():
    path = "test_vault.json"
    salt, entries = vault.create_vault("test123")
    vault.add_entry(entries, 'github', 'jahid', 'secret1')
    vault.save_vault(path, "test123", salt, entries)
    salt2, entries2 = vault.load_vault(path, 'test123')
    assert vault.get_entry(entries2, "github")["password"] == "secret1"
    assert vault.list_sites(entries2) == ["github"]
    assert vault.delete_entry(entries2, "github") == True
    assert vault.get_entry(entries2, "github") is None
    os.remove(path)
    print("test_vault passed")

def test_wrong_passwd():
    path = "test_vault.json"
    salt, entries = vault.create_vault('test123')
    vault.save_vault(path, 'test123', salt, entries)
    failed = False
    try:
        vault.load_vault('wrong_pass')
    except Exception:
        failed = True
    assert failed == True
    os.remove(path)
    print("test wrong passwd passed")

def test_generator():
    p1 = generator.generate_password()
    p2 = generator.generate_password()
    assert len(p1) == 16
    assert p1 != p2
    assert len(generator.generate_password(20)) == 20
    print("test_generator passed")

test_generator()
test_wrong_passwd()
test_vault()
test_encrypt()
test_key()
print("All test passed")