# 🔐 MyPass - Password Manager

A simple password manager built with **Python** and **ttkbootstrap (Tkinter styling)**.  
It allows you to generate secure passwords, auto-copy them to your clipboard, and store login details locally.

---

## ✨ Features (v0.1)
- Generate secure random passwords (letters, numbers, symbols)
- Auto-populate password into entry field
- Copy password to clipboard using `pyperclip`
- Save website, email/username, and password to a local `data.txt` file
- Modern UI with `ttkbootstrap`

---

## 🛠️ Tech Stack
- Python 3.x
- Tkinter
- [ttkbootstrap](https://ttkbootstrap.readthedocs.io/)
- pyperclip

---

## 📦 Installation
Clone the repo and install dependencies:

```bash
git clone https://github.com/martialchess/Password-Manager.git
cd Password-Manager
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt

## Run the app with:
python main.py for tkinter
python ttk_passmanager.py for ttkbootstrap version

📌 Roadmap

 v0.1 - Basic UI + save to text file

 v0.2 - Add JSON storage with exception handling

 v0.3 - Add search functionality for stored logins

 v0.4 - Improve security (hashed storage, etc.)