import tkinter as tk
from tkinter import messagebox as ms
from PIL import Image, ImageTk
import sqlite3

root = tk.Tk()
root.title("Customer Login")

# Fullscreen setup
w, h = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry(f"{w}x{h}+0+0")
root.configure(bg='black')

# Variables
username = tk.StringVar()
password = tk.StringVar()

# Background Image
bg_img = Image.open('l1.jpg')
bg_img = bg_img.resize((w, h), Image.ANTIALIAS)
bg_photo = ImageTk.PhotoImage(bg_img)

bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Login Frame (semi-transparent look using Canvas)
canvas = tk.Canvas(root, width=500, height=420, bg='#0f0f0f', highlightthickness=0)
canvas.place(relx=0.5, rely=0.5, anchor='center')

# Title
title = tk.Label(root, text="LOGIN HERE", font=("Time new Roman", 18, "bold"),
                 bg='#00b894', fg='white')
title.place(relx=0.5, rely=0.36, anchor='center')

# Username
user_label = tk.Label(root, text="Username", font=("Arial", 12), bg="#0f0f0f", fg="white")
user_label.place(relx=0.43, rely=0.42)
user_entry = tk.Entry(root, textvariable=username, font=("Arial", 12), width=30, bd=0, bg="grey", fg="white", insertbackground='white')
user_entry.place(relx=0.43, rely=0.45)

# Password
pass_label = tk.Label(root, text="Password", font=("Arial", 12), bg="#0f0f0f", fg="white")
pass_label.place(relx=0.43, rely=0.51)
pass_entry = tk.Entry(root, textvariable=password, font=("Arial", 12), show="*", width=30, bd=0, bg="grey", fg="white", insertbackground='white')
pass_entry.place(relx=0.43, rely=0.54)

# Remember me and Forgot password
remember = tk.Checkbutton(root, text="Remember me", bg="#0f0f0f", fg="white", selectcolor="#0f0f0f", activebackground="#0f0f0f")
remember.place(relx=0.43, rely=0.58)



# Login button
login_btn = tk.Button(root, text="LOGIN", command=lambda: login(), width=25,
                      font=("Arial", 12, "bold"), bg="#00b894", fg="white", bd=0)
login_btn.place(relx=0.43, rely=0.65)

# Create Account
create_btn = tk.Button(root, text="Create Account", command=lambda: registration(), width=25,
                       font=("Arial", 10), bg="#d63031", fg="white", bd=0)
create_btn.place(relx=0.43, rely=0.71)


# Function Definitions
def registration():
    from subprocess import call
    call(["python", "registration.py"])
    root.destroy()
    




def login():
    with sqlite3.connect('evaluation.db') as db:
        c = db.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS registration 
                     (Fullname TEXT, address TEXT, username TEXT, Email TEXT, Phoneno TEXT, Gender TEXT, age TEXT, password TEXT)''')
        db.commit()

        find_entry = 'SELECT * FROM registration WHERE username = ? and password = ?'
        c.execute(find_entry, [username.get(), password.get()])
        result = c.fetchall()

        if result:
            ms.showinfo("Message", "Login successfully!")
            root.destroy()
            from subprocess import call
            call(["python", "GUI_Master_old.py"])
        else:
            ms.showerror("Error", "Username or Password did not match!")


root.mainloop()
