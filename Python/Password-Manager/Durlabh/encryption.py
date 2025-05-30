import os
import hashlib
import base64
from cryptography.fernet import Fernet as ft

def ask_master_password():
    input_msg = """
Please Enter your Master Password: """

    while True:
        user_password = input(input_msg).strip()
        if user_password:
            return user_password
        if user_password=='b':
            return None
        print("Please enter your password first or (b to go back): ")

def encrypt_data(data, master_password):
    key = generate_key(master_password)
    fernet = ft(key)
    return fernet.encrypt(data.encode())

def decrypt_data(encrypted_data, master_password):
    key = generate_key(master_password)
    fernet = ft(key)
    return fernet.decrypt(encrypted_data.encode()).decode()

def generate_key(master_password):
    """hashing the master password to secure"""

    hashed_password = hashlib.sha256(master_password.encode()).digest()
    key = base64.urlsafe_b64encode(hashed_password)
    return key
