import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from random import choice, randint, shuffle
import string
import pyperclip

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
    entries["password"].delete(0, END)
    entries["password"].insert(0, password)

    # Save it to clipboard
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
DEFAULT_EMAIL = "test@test.com"

def save():
    # Get all current inputs
    data = {key: entry.get() for key, entry in entries.items()}

    # Validation (dynamic missing fields)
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
                f"Email: {data['email']}\n"
                f"Password: {data['password']}\n\n"
                "Is it ok to save?"
    )

    if not ok_to_save:
        return

    # Save to file
    with open("data.txt", "a") as file:
        file.write(f'{data["website"]} | {data["email"]} | {data["password"]}\n')

    # Clear fields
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
web_input.grid(column=1, row=1, columnspan=2, sticky="ew", pady=5, padx=15)
web_input.focus()

email_input = tb.Entry(window, width=35, bootstyle="info")
email_input.grid(column=1, row=2, columnspan=2, sticky="ew", pady=5, padx=15)
email_input.insert(0, DEFAULT_EMAIL)

pass_input = tb.Entry(window, bootstyle="info")
pass_input.grid(column=1, row=3, sticky="ew", pady=5, padx=15)

# Dict of entries for easy access
entries = {
    "website": web_input,
    "email": email_input,
    "password": pass_input
}

# Buttons
gen_pass = tb.Button(window, text="Generate Password", bootstyle="secondary-outline", command=generate_password)
gen_pass.grid(column=2, row=3, sticky="ew", padx=15)

add_pass = tb.Button(window, text="Add", bootstyle="success-outline", command=save)
add_pass.grid(column=1, row=4, columnspan=2, sticky="ew", pady=15, padx=15)

# Grid scaling for responsiveness
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2, weight=1)

window.mainloop()
