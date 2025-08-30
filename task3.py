import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip  # Install via: pip install pyperclip

# --- Password generation function ---
def generate_password():
    length = int(length_entry.get())
    use_upper = upper_var.get()
    use_lower = lower_var.get()
    use_numbers = number_var.get()
    use_special = special_var.get()
    
    if length < 4:
        messagebox.showerror("Error", "Password length must be at least 4.")
        return
    
    character_pool = ""
    if use_upper:
        character_pool += string.ascii_uppercase
    if use_lower:
        character_pool += string.ascii_lowercase
    if use_numbers:
        character_pool += string.digits
    if use_special:
        character_pool += string.punctuation
    
    if not character_pool:
        messagebox.showerror("Error", "Select at least one character type.")
        return
    
    # Ensure password meets all selected complexity rules
    password = []
    if use_upper:
        password.append(random.choice(string.ascii_uppercase))
    if use_lower:
        password.append(random.choice(string.ascii_lowercase))
    if use_numbers:
        password.append(random.choice(string.digits))
    if use_special:
        password.append(random.choice(string.punctuation))
    
    # Fill the rest of the password
    while len(password) < length:
        password.append(random.choice(character_pool))
    
    random.shuffle(password)
    final_password = ''.join(password)
    
    password_entry.delete(0, tk.END)
    password_entry.insert(0, final_password)

# --- Copy to clipboard ---
def copy_to_clipboard():
    password = password_entry.get()
    if password:
        pyperclip.copy(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "No password to copy.")

# --- GUI Setup ---
root = tk.Tk()
root.title("Advanced Password Generator")
root.geometry("400x350")

# Password length
tk.Label(root, text="Password Length:").pack(pady=5)
length_entry = tk.Entry(root)
length_entry.pack(pady=5)
length_entry.insert(0, "12")

# Complexity options
upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
special_var = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Include Uppercase Letters", variable=upper_var).pack(anchor='w', padx=20)
tk.Checkbutton(root, text="Include Lowercase Letters", variable=lower_var).pack(anchor='w', padx=20)
tk.Checkbutton(root, text="Include Numbers", variable=number_var).pack(anchor='w', padx=20)
tk.Checkbutton(root, text="Include Special Characters", variable=special_var).pack(anchor='w', padx=20)

# Generate button
tk.Button(root, text="Generate Password", command=generate_password, bg="lightblue").pack(pady=10)

# Password display
password_entry = tk.Entry(root, width=30, font=("Arial", 14))
password_entry.pack(pady=5)

# Copy button
tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard, bg="lightgreen").pack(pady=5)

root.mainloop()
