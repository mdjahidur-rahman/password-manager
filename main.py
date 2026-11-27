import sys
import os
import getpass

from cryptography.exceptions import InvalidTag

import constants
import vault
import generator

PATH = constants.VAULT_FILENAME

def ask_master():
    return getpass.getpass("Master Password: ")

def unlock():
    # Open the vault. Returns (password, salt, entries), or None if fail.
    if not os.path.exists(PATH):
        print("No vault yet. Run: python main.py init")
        return None
    password = ask_master()
    try:
        salt, entries = vault.load_vault(PATH, password)
    except InvalidTag:
        print("Wrong master password.")
        return None
    return password, salt, entries

def cmd_init():
    if os.path.exists(PATH):
        print("Vault already created!")
        return
    password = getpass.getpass("New Password: ")
    again = getpass.getpass("Confirm Password: ")
    if password != again:
        print("Password do not match!")
        return
    salt, entries = vault.create_vault(password)
    vault.save_vault(PATH, password, salt, entries)
    print("Vault_created")

def cmd_add(site):
    # Add one site password, then save (lock) again.
    result = unlock()
    if result is None:
        return
    password, salt, entries = result
    username = input("Username: ")
    site_password = getpass.getpass("Site password: ")
    notes = input("Notes (can be empty): ")
    vault.add_entry(entries, site, username, site_password, notes)
    vault.save_vault(PATH, password, salt, entries)
    print("Saved:", site)

def cmd_get(site):
    # Show one site password.
    result = unlock()
    if result is None:
        return
    password, salt, entries = result
    entry = vault.get_entry(entries, site)
    if entry is None:
        print("Not found:", site)
        return
    print("Username:", entry["username"])
    print("Password:", entry["password"])
    print("Notes:", entry["notes"])


def cmd_list():
    # Show site names only.
    result = unlock()
    if result is None:
        return
    password, salt, entries = result
    sites = vault.list_sites(entries)
    if not sites:
        print("(empty)")
        return
    for site in sites:
        print(site)


def cmd_delete(site):
    # Delete one site, then save again.
    result = unlock()
    if result is None:
        return
    password, salt, entries = result
    if vault.delete_entry(entries, site):
        vault.save_vault(PATH, password, salt, entries)
        print("Deleted:", site)
    else:
        print("Not found:", site)

def cmd_gen(length_text=None):
    if length_text==None:
        print(generator.generate_password())
    else:
        print(generator.generate_password(int(length_text)))


def cmd_change_password():
    # Unlock with old password, save again with new password.
    result = unlock()
    if result is None:
        return
    password, salt, entries = result
    new_password = getpass.getpass("New master password: ")
    again = getpass.getpass("Type it again: ")
    if new_password != again:
        print("Passwords do not match.")
        return
    vault.save_vault(PATH, new_password, salt, entries)
    print("Master password changed.")


def main():
    if len(sys.argv) < 2:
        print("Commands: init, add, get, list, delete, gen, change-password")
        return
    command = sys.argv[1]
    if command == "init":
        cmd_init()
    elif command == "add":
        cmd_add(sys.argv[2])
    elif command == "get":
        cmd_get(sys.argv[2])
    elif command == "list":
        cmd_list()
    elif command == "delete":
        cmd_delete(sys.argv[2])
    elif command == "gen":
        if len(sys.argv) > 2:
            cmd_gen(sys.argv[2])
        else:
            cmd_gen()
    elif command == "change-password":
        cmd_change_password()
    else:
        print("Unknown command:", command)

main()    