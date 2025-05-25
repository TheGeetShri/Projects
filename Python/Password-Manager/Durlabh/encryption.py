import os
from cryptography.fernet import Fernet as ft

KEY_FILE = "key.key"

def load_key():
    if not os.path.exists(KEY_FILE):
        generate_key()
    try:
        with open(KEY_FILE, 'rb') as key_file:
            return key_file.read()
    except Exception:
        print("[!] Error: key.key is corrupted or empty. Cannot decrypt....")
        return None

def save_key(key):
    with open(KEY_FILE, 'wb') as key_file:
        key_file.write(key)

def generate_key():
    key = ft.generate_key()
    save_key(key)

token = ft(load_key())
