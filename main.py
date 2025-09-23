from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import string
import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = string.ascii_letters
    numbers = string.digits
    symbols = "!#$%&()*+"

    # Build the password parts using comprehensions
    password_list = (
         [choice(letters) for _ in range(randint(8, 10))]
         + [choice(symbols) for _ in range(randint(2, 4))]
         + [choice(numbers) for _ in range(randint(2, 4))]
    )

    shuffle(password_list)
    password = "".join(password_list)

    # Auto populate the password entry field
    entries["password"].insert(0, password)

    # Save it to Pyperclip
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
DEFAULT_EMAIL = "test@test.com"


def save():
    # Get all current inputs
    data = {key: entry.get() for key, entry in entries.items()}
    
    # Validation
    missing_fields = [field for field, value in data.items() if not value]
    if missing_fields:
        field_labels = {
            "website": "Website",
            "email": "Email/Username",
            "password": "Password"
        }
        msg = "The following field(s) cannot be empty:\n" + "\n".join(
            f"- {field_labels[field]}" for field in missing_fields
        )
        messagebox.showwarning(title="Input Error", message=msg)
        return

    # Confirmation
    ok_to_save = messagebox.askokcancel(
        title=data["website"], 
        message=f"These are the details entered: \n" 
                f"Email: {data['email']} \n"
                f"Password: {data['password']} \n\n" 
                "Is it ok to save?"
    )
    if not ok_to_save:
        return

    # ---------------- JSON HANDLING ---------------- #
    new_data = {
        data["website"]: {
            "email": data["email"],
            "password": data["password"]
        }
    }

    try:
        with open("data.json", "r") as file:
            existing_data = json.load(file)   # Load current JSON data
    except FileNotFoundError:
        existing_data = {}   # If no file exists, start fresh
    except json.JSONDecodeError:
        existing_data = {}   # If file is empty or corrupted, reset

    # Update existing data with the new entry
    existing_data.update(new_data)

    # Save updated data back to file
    with open("data.json", "w") as file:
        json.dump(existing_data, file, indent=4)

    # ---------------- CLEANUP ---------------- #
    entries["website"].delete(0, "end")
    entries["password"].delete(0, "end")
    entries["email"].delete(0, "end")
    entries["email"].insert(0, DEFAULT_EMAIL)

    return new_data




# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("MyPass")
window.config(padx=50, pady=50)

# Space between Rows
for i in range(1, 5):
    window.grid_rowconfigure(i, pad=10)

# Make columns 1 and 2 expand equally
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2, weight=1)

btn_style = {
    "bg": "white",
    "fg": "black",
    "font": ("Arial", 8, "normal"),   # smaller font
    "borderwidth": 1,
    "highlightthickness": 1,
    "highlightbackground": "#ccc",
    "highlightcolor": "#ccc",
    "padx": 4,   # smaller horizontal padding
    "pady": 2    # smaller vertical padding
}

# Canvas
canvas = Canvas(width=200, height=200)
pass_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=pass_img)
canvas.grid(column=1, row=0, columnspan=2)

# Labels

website = Label(text="Website:")
website.grid(column=0, row=1)

user_email = Label(text="Email/Username:")
user_email.grid(column=0, row=2)

password = Label(text="Password:")
password.grid(column=0, row=3)

# Entry

web_input = Entry(width=35)
web_input.grid(column=1, row=1, columnspan=2, sticky="ew")
web_input.focus()

email_input = Entry(width=35)
email_input.grid(column=1, row=2, columnspan=2, sticky="ew")
email_input.insert(0, "test@test.com")

pass_input = Entry(width=21)
pass_input.grid(column=1, row=3, sticky="ew")

# Create multiple Entry fields

entries = {
    "website": web_input, 
    "email": email_input,
    "password": pass_input
}

# Buttons

gen_pass = Button(text="Generate Password", **btn_style, command=generate_password)
gen_pass.grid(column=2, row=3, sticky="ew", padx=1)

add_pass = Button(text="Add", **btn_style, command=save)
add_pass.grid(column=1, row=4, columnspan=2, sticky="ew")











window.mainloop()

