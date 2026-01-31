import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pymysql
import subprocess
import sys
import os

# ---------------- DATABASE CONNECTION ----------------
def connect_db():
    try:
        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="yash6385",
            database="vehicle"
        )
        return conn
    except Exception as e:
        messagebox.showerror("Database Error", f"Connection Failed:\n{e}")
        return None

# ---------------- LOGIN FUNCTION ----------------
def login():
    username = entry_user.get().strip()
    password = entry_pass.get().strip()

    if username == "" or password == "":
        messagebox.showwarning("Input Error", "Please enter both Username and Password")
        return

    conn = connect_db()
    if conn is None:
        return

    try:
        cur = conn.cursor()
        query = "SELECT * FROM login WHERE username=%s AND password=%s"
        cur.execute(query, (username, password))
        result = cur.fetchone()

        cur.close()
        conn.close()

        if result:
            messagebox.showinfo("Login Success", f"Welcome, {username}")
            root.destroy()

            # Path of next page
            script_path = r"C:\DATA SCIENCE\PYTHON PROJECT\FORM PAGE.py"

            if os.path.isfile(script_path):
                subprocess.Popen([sys.executable, script_path])
            else:
                messagebox.showerror("File Error", "FORM PAGE.py not found")

        else:
            messagebox.showerror("Login Failed", "Invalid Username or Password")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ---------------- GUI SETUP ----------------
root = tk.Tk()
root.title("Login Page")
root.geometry("700x650")
root.resizable(False, False)

# ---------------- BACKGROUND IMAGE ----------------
try:
    img_path = r"C:\Users\akilk\Downloads\Blue Eclipse Car-1300x650.jpg"
    bg_image = Image.open(img_path).resize((700, 650))
    bg_photo = ImageTk.PhotoImage(bg_image)
    bg_label = tk.Label(root, image=bg_photo)
    bg_label.place(x=0, y=0)
except:
    root.configure(bg="white")

# ---------------- LOGIN UI ----------------
frame = tk.Frame(root, bg="white", padx=30, pady=30)
frame.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(frame, text="LOGIN", font=("Arial", 20, "bold"), bg="white").pack(pady=20)

tk.Label(frame, text="Username", font=("Arial", 12, "bold"), bg="white").pack(anchor="w")
entry_user = tk.Entry(frame, width=30)
entry_user.pack(pady=5)

tk.Label(frame, text="Password", font=("Arial", 12, "bold"), bg="white").pack(anchor="w")
entry_pass = tk.Entry(frame, width=30, show="*")
entry_pass.pack(pady=5)

tk.Button(
    frame,
    text="Login",
    width=20,
    font=("Arial", 12, "bold"),
    command=login
).pack(pady=20)

root.mainloop()
