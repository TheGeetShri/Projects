import json
import os
from cryptography.fernet import InvalidToken
from GeetShri import encryption

DATA_FILE = 'data.json'

def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    
    try:
        with open(DATA_FILE, 'r') as file:
            data = json.load(file)
            return data
    except json.JSONDecodeError:
        print(f"[!] Error: data.json is corrupted or empty. Resetting file....")
        return {}

def save_data(data):
    with open(DATA_FILE, 'w') as file:
        json.dump(data, file, indent=4)

def get_input(label):
    while True:
        value = input(label).strip()
        if value:
            return value
        print("This field cannot be empty")

def add_passwords(data):
    total_pswd = sum(1 for accounts in data.values() for acc in accounts if acc.get('username'))

    print(f"|===== Total Saved Passwords: {total_pswd}. =====|")
    website = get_input("🌐 Website: ").title()
    username = get_input("👤 Username: ")
    password = get_input("🔑 Password: ")

    print(f"You entered:\n🌐 Website: {website}\n👤 Username: {username}\n🔑 Password: {password}")

    while True:
        confirm = get_input("Save this (y/n): ").lower()
        if confirm == 'y':
            break
        elif confirm == 'n':
            print("Cancelled. Going back.")
            return
        else:
            print("Invalid input. Please enter 'y' or 'n'.")
    
    master_password = encryption.ask_master_password()
    encrypted_password = encryption.encrypt_data(password, master_password).decode()
    if website in list(data.keys()):
        data[website].append({
            'username': username,
            'password': encrypted_password
        })
    else:
        data[website] = [{
            'username': username,
            'password': encrypted_password
        }]

    save_data(data)
    print(f"[✔] Password saved for '{website}'.")

def select_account(data):

    if not data:
        print(f"[i] Error, No Password Saved")
        return

    websites = list(data.keys())
    for i, site in enumerate(websites, 1):
        print(f"{i}. {site}")
    choice = input("Enter number to view username/passwords (or 'b' to go back): ")
    try:
        if choice.lower() == 'b':
            return
        elif 1<= int(choice) <= len(websites):
            index = int(choice)-1
            master_password = encryption.ask_master_password()
            website = websites[index]
            print(f"Accounts for Website: {website}")
            total_username = []
            for i, creds in enumerate(data[website], 1):
                print(f"   {i}.👤 Username: {creds['username']}")
                total_username.append(creds['username'])
                try:
                    decrypted_password = encryption.decrypt_data(creds['password'], master_password)
                    print(f"     🔑 Password: {decrypted_password}")
                except InvalidToken:
                    print("   [!] Error: Unable to decrypt password (Invalid encryption key or corrupted data).")
            return data, website, total_username
        else:
            print("[i] Invalid Input")
    except Exception as e:
        print(f"[i] Invalid Input: {e} ")

def view_passwords(data):
    select_account(data)

def delete_passwords(data):
    try:
        data, website, total_username = select_account(data)
    except:
        return
    
    remove_choice = input("Enter number to delete (or 'a' to delete all): ").strip()
    try:
        if remove_choice.lower() == 'a':
            del data[website]
            print(f"Deleted all usersname & passwords of Website: '{website}'.")
            save_data(data)
        elif 1 <= int(remove_choice) <= len(total_username):
            index = int(remove_choice)-1
            deleted_password = data[website].pop(index)
            print(f"Deleted {deleted_password['username']} from Website: '{website}'.")

            if not data[website]:
                del data[website]
            save_data(data)
        else:
            print(f"Invalid choice")
    except Exception as e:
        print(f"[!] Invalid Input: {e}")

def main():
    while True:
        wlc_msg = """
1. Add Passwords
2. View Passwords
3. Delete Passwords
4. Exit"""
        choice = input(f"{wlc_msg}\nEnter choice (1/2/3/4): ").strip()

        if not choice:
            print("[!] Please enter you choice first (1/2/3/4).")
            continue
        elif not choice.isdigit():
            print("[i] only number is allowed.")
            continue
        elif not 1 <= int(choice) <= 4:
            print("[i] Invalid Input.")
            continue
        
        data = load_data()
        if choice == '1':
            add_passwords(data)
        elif choice == '2':
            view_passwords(data)
        elif choice == '3':
            delete_passwords(data)
        else:
            print("Goodbye! Thanks for using me.")
            break

if __name__ == '__main__':
    main()
