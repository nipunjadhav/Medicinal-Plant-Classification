# -*- coding: utf-8 -*-ss
"""
Created on Tue May  4 17:28:41 2021

@author: user
"""

from tkinter import *
import tkinter as tk


import tkinter as tk
from tkinter import ttk, LEFT, END
from PIL import Image, ImageTk
from tkinter.filedialog import askopenfilename
import cv2
import numpy as np
import time
import sqlite3
# import tfModel_test as tf_test
global fn
fn = ""


root = tk.Tk()

root.title("medicinal plant Using Machine Learning ")
root.geometry("1600x900")
w, h = root.winfo_screenwidth(), root.winfo_screenheight()


bg = Image.open("p5.webp")

# bg.resize((1366,500),Image.ANTIALIAS)
# print(w,h)
bg_img = ImageTk.PhotoImage(bg)
bg_lbl = tk.Label(root, image=bg_img)
bg_lbl.place(x=0, y=93, relwidth=1, relheight=1)

'''
bg = PhotoImage(file="image3.jpg")
label1 = Label(root, image=bg)
label1.place(x=0, y=0)
'''


img1 = ImageTk.PhotoImage(Image.open("m1.jpg"))

img2 = ImageTk.PhotoImage(Image.open("m2.jpg"))

img3 = ImageTk.PhotoImage(Image.open("m5.jpg"))

#img4 = ImageTk.PhotoImage(Image.open("img7.jpg"))

logo_label = tk.Label()
logo_label.place(x=60, y=250)

x = 1


def move():
	global x
	if x == 4:
		x = 1
	if x == 1:
		logo_label.config(image=img1)
	elif x == 2:
		logo_label.config(image=img2)
	elif x == 3:
		logo_label.config(image=img3)
     # elif x ==4:
     #    logo_label.config(image=img4)
	x = x+1
	root.after(1000, move)

# calling the function
move()


lbl = tk.Label(root, text="Medicinal Plant and Disease Prediction", font=('times', 35, 'bold'), width=60, height=1, bg="#13919b", fg="white")
lbl.place(x=0, y=0)





from tkinter import messagebox as ms


def Login():
    from subprocess import call
    call(["python","login.py"])
def Register():
    from subprocess import call
    call(["python","registration.py"])
    
def window():
    root.destroy()

'''
w,h = root.winfo_screenwidth(),root.winfo_screenheight()
root.geometry("%dx%d+0+0"%(w,h))
root.configure(background="#17202A")
'''

wlcm=tk.Label(root,text="Medicinal Plant ",font=("Roboto",22,"bold"), bg='pink')
wlcm.place(x=330,y=270)

def on_enter(e):
    e.config(bg="#13919b", fg="white", relief="flat")  # Hover effect

def on_leave(e):
    e.config(bg="#9ef0c2", fg="#13919b", relief="solid")  # Normal state



def create_glass_button(parent, text, command, x, y):
    button = tk.Button(parent, text=text, command=command, width=20, height=2, bd=0,
                       background="white", foreground="#13919b", font=("times new roman", 14, "bold"),
                       relief="solid", borderwidth=2)
    button.place(x=x, y=y)
    button.bind("<Enter>", lambda e: on_enter(button))  # Hover effect
    button.bind("<Leave>", lambda e: on_leave(button))  # Hover effect
    button.config(bg="#ffffff", fg="#13919b", relief="flat", activebackground="#13919b", activeforeground="white")
    return button

# Create buttons with a frosted glass effect
create_glass_button(root, "Register", Register, 1100, 350)
create_glass_button(root, "Login", Login, 1100, 450)

create_glass_button(root, "Exit", window, 1100, 550)



root.mainloop()
