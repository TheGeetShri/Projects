import tkinter as tk
from tkinter import messagebox

def save_password():
    pass

def main():
    root = tk.Tk()
    root.title("Password Manager")
    root.config(padx=50, pady=50)
    root.resizable(False, False)

    # Labels
    tk.Label(text="Website:").grid(row=0, column=0)
    tk.Label(text="Email/Username:").grid(row=1, column=0)
    tk.Label(text="Password:").grid(row=2, column=0)

    #Entries
    website_entry = tk.Entry(width=35)
    website_entry.grid(row=0, column=1, columnspan=2)
    website_entry.focus()

    username_entry = tk.Entry(width=35)
    username_entry.grid(row=1, column=1, columnspan=2)
    
    password_entry = tk.Entry(width=35)
    password_entry.grid(row=2, column=1, columnspan=2)

    # Buttons
    save_button = tk.Button(text="Save Password", width=10, command=save_password)
    save_button.grid(row=0, column=3, columnspan=2)

    root.mainloop()

if __name__ == '__main__':
    main()