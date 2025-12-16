import tkinter as tk
from tkinter import ttk, LEFT, END
from PIL import Image, ImageTk
from tkinter.filedialog import askopenfilename
import cv2
import numpy as np
import time
import CNNModel
from keras.models import load_model
import os

# Valid image check
TRAIN_DIR = "training_set"
TEST_DIR = "testing_set"

def is_valid_image(file_path):
    abs_path = os.path.abspath(file_path)
    train_path = os.path.abspath(TRAIN_DIR)
    test_path = os.path.abspath(TEST_DIR)
    return abs_path.startswith(train_path) or abs_path.startswith(test_path)

# GUI Initialization
root = tk.Tk()
root.configure(background="seashell2")
w, h = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry("%dx%d+0+0" % (w, h))
root.title("Medicinal Plant and Disease Prediction")

# Background Images
img = ImageTk.PhotoImage(Image.open("1.jpg"))
img2 = ImageTk.PhotoImage(Image.open("2.jpg"))
img3 = ImageTk.PhotoImage(Image.open("3.jpg"))
logo_label = tk.Label()
logo_label.place(x=0, y=0)

x = 1
def move():
    global x
    if x == 4:
        x = 1
    if x == 1:
        logo_label.config(image=img)
    elif x == 2:
        logo_label.config(image=img2)
    elif x == 3:
        logo_label.config(image=img3)
    x = x + 1
    root.after(2000, move)

move()

# Scrolling Banner
def shift():
    x1, y1, x2, y2 = canvas.bbox("marquee")
    if (x2 < 0 or y1 < 0):
        x1 = canvas.winfo_width()
        y1 = canvas.winfo_height() // 2
        canvas.coords("marquee", x1, y1)
    else:
        canvas.move("marquee", -2, 0)
    canvas.after(1000 // fps, shift)

canvas = tk.Canvas(root, bg="#b892b6")
canvas.pack()
canvas.place(x=0, y=0)
text_var = "Medicinal Plant and Disease Prediction"
canvas.create_text(0, -2000, text=text_var, font=('Raleway', 25, 'bold'), fill='white', tags=("marquee",), anchor='w')
canvas['width'] = 1600
canvas['height'] = 50
fps = 40
shift()

# Frame
frame_alpr = tk.LabelFrame(root, text=" --Process-- ", width=220, height=400, bd=5, font=('times', 14, 'bold'), bg="#b892b6")
frame_alpr.place(x=50, y=120)

global fn, image_preprocessed, valid_image
fn = ""
image_preprocessed = False
valid_image = False

def update_label(str_T):
    result_label = tk.Label(root, text=str_T, width=50, font=('times', 20, 'bold'), bg='#dbb6e1', fg='black')
    result_label.place(x=400, y=450)

def openimage():
    global fn, image_preprocessed, valid_image
    fileName = askopenfilename(title='Select image for analysis', filetypes=[("all files", "*.*")])
    if fileName:
        fn = fileName
        valid_image = is_valid_image(fileName)
        image_preprocessed = False
        img = Image.open(fn).resize((200, 200))
        imgtk = ImageTk.PhotoImage(img)
        display = tk.Label(root, image=imgtk, height=250, width=250)
        display.image = imgtk
        display.place(x=300, y=100)

def convert_grey():
    global fn, image_preprocessed
    if fn == "":
        update_label("Please select image first!")
        return
    img = Image.open(fn).resize((200, 200))
    img_array = np.array(img)
    gs = cv2.cvtColor(cv2.imread(fn, 1), cv2.COLOR_RGB2GRAY)
    gs = cv2.resize(gs, (img_array.shape[0], img_array.shape[1]))
    retval, threshold = cv2.threshold(gs, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    im = Image.fromarray(gs)
    imgtk = ImageTk.PhotoImage(image=im)
    img2 = tk.Label(root, image=imgtk, height=250, width=250, bg='white')
    img2.image = imgtk
    img2.place(x=580, y=100)

    im_th = Image.fromarray(threshold)
    imgtk_th = ImageTk.PhotoImage(image=im_th)
    img3 = tk.Label(root, image=imgtk_th, height=250, width=250)
    img3.image = imgtk_th
    img3.place(x=880, y=100)

    image_preprocessed = True

def test_model_proc(fn):
    IMAGE_SIZE = 64
    model = load_model(r'F:/2024 project group/24ACK002 - medicinal plant/100%medicinal plant_GUI/medicinal plant/model1..h5py')
    img = Image.open(fn)
    img = img.resize((IMAGE_SIZE, IMAGE_SIZE))
    img = np.array(img).reshape(1, IMAGE_SIZE, IMAGE_SIZE, 3).astype('float32') / 255.0
    prediction = model.predict(img)
    Nutrient = np.argmax(prediction)

    if Nutrient == 0:
        Cd = "Aloevera \n fresh gel, juice and other formulations \n for health, medicinal and cosmetic purpose."
    elif Nutrient == 1:
        Cd = "Amla \n powder, syrups and oils, dried and treated \n slices, crushed and pasty form (as in Chawanprash)."
    elif Nutrient == 2:
        Cd = "Betel \n quids, a mixture of tobacco, powdered or \n sliced betel nut, and other ingredients."
    elif Nutrient == 3:
        Cd = "Curry_Leaf \n A Grade Dried Curry Leaves \n Organic Curry Leaves Powder Curry Leaf "
    elif Nutrient == 4:
        Cd = "Nagadali \n cultivated as a medicinal herb, as a condiment,\n  and to a lesser extent as an insect repellent."
    elif Nutrient == 5:
        Cd = "Raktachandini \n Raktachandan's Raw Herb , Raktachandan's Oil,  \n  Raktachandan's Powder."
    elif Nutrient == 6:
        Cd = "Wood_sorel \n high vitamin C content , cooking medicinal purposes"
    return Cd

def test_model():
    global fn, valid_image, image_preprocessed
    if fn != "":
        if not valid_image:
            update_label("Invalid image. Please select a valid dataset image.")
            return
        if not image_preprocessed:
            update_label("Please preprocess the image first before prediction.")
            return
        update_label("Model Testing Start...............")
        start = time.time()
        X = test_model_proc(fn)
        X1 = "{0}".format(X)
        end = time.time()
        ET = "Execution Time: {0:.4} seconds".format(end - start)
        msg = "Image Testing Completed..\n" + X1 + '\n' + ET
        fn = ""
        image_preprocessed = False  # reset after testing
    else:
        msg = "Please Select Image For Prediction...."
    update_label(msg)


def process():
    from subprocess import call
    call(['python', 'precautions.py'])

def window():
    root.destroy()

# Buttons
button1 = tk.Button(frame_alpr, text=" Select_Image ", command=openimage, width=15, height=1, font=('times', 15, ' bold '), bg="white", fg="black")
button1.place(x=10, y=40)

button2 = tk.Button(frame_alpr, text="Image_preprocess", command=convert_grey, width=15, height=1, font=('times', 15, ' bold '), bg="white", fg="black")
button2.place(x=10, y=100)

button3 = tk.Button(frame_alpr, text="CNN_Prediction", command=test_model, width=15, height=1, font=('times', 15, ' bold '), bg="white", fg="black")
button3.place(x=10, y=170)

button4 = tk.Button(frame_alpr, text="Precautions", command=process, width=12, height=1, font=('times', 15, ' bold '), bg="white", fg="black")
button4.place(x=10, y=230)

exit = tk.Button(frame_alpr, text="Exit", command=window, width=15, height=1, font=('times', 15, ' bold '), bg="black", fg="white")
exit.place(x=10, y=290)

root.mainloop()
