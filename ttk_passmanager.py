import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from random import choice, randint, shuffle
import string
import pyperclip
import json
import re

# ---------------------------- CONSTANTS ------------------------------- #
DEFAULT_EMAIL = "test@test.com"

# ---------------------------- HELPERS ------------------------------- #
def normalize_site(site: str) -> str:
    site = site.strip().lower()
    site = re.sub(r"^https?://", "", site)  # remove http(s)://
    site = site.removeprefix("www.")        # remove leading www.
    site = site.rstrip("/")                 # remove trailing slash
    return site

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = string.ascii_letters
    numbers = string.digits
    symbols = "!#$%&()*+"

    password_list = (
        [choice(letters) for _ in range(randint(8, 10))]
        + [choice(symbols) for _ in range(randint(2, 4))]
        + [choice(numbers) for _ in range(randint(2, 4))]
    )
    shuffle(password_list)
    password = "".join(password_list)

    entries["password"].delete(0, END)
    entries["password"].insert(0, password)
    pyperclip.copy(password)

# ---------------------------- FIND PASSWORD ------------------------------- #
def find_password():
    website = normalize_site(entries["website"].get())

    try:
        with open("data.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showwarning("Not Found", "No password file found yet.")
        return
    except json.JSONDecodeError:
        messagebox.showwarning("Error", "Password file is corrupted.")
        return

    if website in data:
        email = data[website]["email"]
        password = data[website]["password"]

        entries["email"].delete(0, END)
        entries["email"].insert(0, email)

        entries["password"].delete(0, END)
        entries["password"].insert(0, password)

        pyperclip.copy(password)
    else:
        messagebox.showwarning("Not Found", f"No details for {website} exist.")

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    data = {key: entry.get() for key, entry in entries.items()}

    # Validation
    missing = [field for field, val in data.items() if not val]
    if missing:
        labels = {"website": "Website", "email": "Email/Username", "password": "Password"}
        msg = "The following field(s) cannot be empty:\n" + "\n".join(
            f"- {labels[field]}" for field in missing
        )
        messagebox.showwarning("Input Error", msg)
        return

    # Confirmation
    ok = messagebox.askokcancel(
        title=data["website"],
        message=f"Email: {data['email']}\nPassword: {data['password']}\n\nSave this entry?"
    )
    if not ok:
        return

    # Save
    site_key = normalize_site(data["website"])
    new_data = {site_key: {"email": data["email"], "password": data["password"]}}

    try:
        with open("data.json", "r") as file:
            existing_data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        existing_data = {}

    existing_data.update(new_data)

    with open("data.json", "w") as file:
        json.dump(existing_data, file, indent=4)

    # Clear inputs
    entries["website"].delete(0, END)
    entries["password"].delete(0, END)
    entries["email"].delete(0, END)
    entries["email"].insert(0, DEFAULT_EMAIL)

# ---------------------------- UI SETUP ------------------------------- #
window = tb.Window(themename="flatly")
window.title("MyPass")
window.geometry("600x450")

# Logo
canvas = tb.Canvas(window, width=200, height=200, highlightthickness=0)
pass_img = tb.PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=pass_img)
canvas.grid(column=1, row=0, columnspan=2, pady=(0, 20))

# Labels
tb.Label(window, text="Website:").grid(column=0, row=1, sticky="e", padx=10, pady=5)
tb.Label(window, text="Email/Username:").grid(column=0, row=2, sticky="e", padx=10, pady=5)
tb.Label(window, text="Password:").grid(column=0, row=3, sticky="e", padx=10, pady=5)

# Entries
web_input = tb.Entry(window, width=35, bootstyle="info")
web_input.grid(column=1, row=1, columnspan=1, sticky="ew", pady=5, padx=15)
web_input.focus()

email_input = tb.Entry(window, width=35, bootstyle="info")
email_input.grid(column=1, row=2, columnspan=2, sticky="ew", pady=5, padx=15)
email_input.insert(0, DEFAULT_EMAIL)

pass_input = tb.Entry(window, bootstyle="info")
pass_input.grid(column=1, row=3, sticky="ew", pady=5, padx=15)

# Dict of entries
entries = {"website": web_input, "email": email_input, "password": pass_input}

# Buttons
search_btn = tb.Button(window, text="Search", bootstyle="primary-outline", command=find_password)
search_btn.grid(column=2, row=1, sticky="ew", padx=15)

gen_pass = tb.Button(window, text="Generate Password", bootstyle="secondary-outline", command=generate_password)
gen_pass.grid(column=2, row=3, sticky="ew", padx=15)

add_pass = tb.Button(window, text="Add", bootstyle="success-outline", command=save)
add_pass.grid(column=1, row=4, columnspan=2, sticky="ew", pady=15, padx=15)

# Grid scaling
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2, weight=1)

window.mainloop()
