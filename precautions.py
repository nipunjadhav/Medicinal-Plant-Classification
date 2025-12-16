import tkinter as tk
from tkinter import ttk, LEFT, END
from PIL import Image , ImageTk 
from tkinter.filedialog import askopenfilename
import cv2
import numpy as np


global fn
fn=""
##############################################+=============================================================
root = tk.Tk()
root.configure(background="seashell2")
#root.geometry("1300x700")


w, h = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry("%dx%d+0+0" % (w, h))
root.title("Medicinal Plant and Disease Prediction")



bg = Image.open("bb.jpg")

# bg.resize((1366,500),Image.ANTIALIAS)
# print(w,h)
bg_img = ImageTk.PhotoImage(bg)
bg_lbl = tk.Label(root, image=bg_img)
bg_lbl.place(x=0, y=0, relwidth=1, relheight=1)

# calling the function
def shift():
    x1,y1,x2,y2 = canvas.bbox("marquee")
    if(x2<0 or y1<0): #reset the coordinates
        x1 = canvas.winfo_width()
        y1 = canvas.winfo_height()//2
        canvas.coords("marquee",x1,y1)
    else:
        canvas.move("marquee", -2, 0)
    canvas.after(1000//fps,shift)

canvas=tk.Canvas(root,bg="grey")
canvas.pack()
canvas.place(x=0, y=0)
text_var="Medicinal Plant and Disease Prediction"
text=canvas.create_text(0,-2000,text=text_var,font=('Raleway',25,'bold'),fill='white',tags=("marquee",),anchor='w')
x1,y1,x2,y2 = canvas.bbox("marquee")
width = 1600
height = 50
canvas['width']=width
canvas['height']=height
fps=40    #Change the fps to make the animation faster/slower
shift()   #Function Calling




frame_alpr = tk.LabelFrame(root, text=" --Process-- ", width=300, height=600, bd=5, font=('times', 14, ' bold '),bg="grey")
frame_alpr.grid(row=0, column=0, sticky='nw')
frame_alpr.place(x=60, y=120)





def Alovera():
    image2 =Image.open('alo.webp')
    image2 =image2.resize((300,300), Image.ANTIALIAS)

    background_image=ImageTk.PhotoImage(image2)

    background_label = tk.Label(root, image=background_image)

    background_label.image = background_image

    background_label.place(x=550, y=250)
    
    label=tk.Label(root,text='''acne, lichen planus \n (a very itchy rash on the skin or in the mouth),\n oral submucous fibrosis, burning mouth syndrome, \n burns, and radiation-induced skin toxicity''',font=('Times', 15, 'bold'),width=50,bg="#dbb6e1",fg="black",height=20)
    label.place(x=900,y=200)
    
        
def Amla():
    image2 =Image.open('amla.png')
    image2 =image2.resize((300,300), Image.ANTIALIAS)

    background_image=ImageTk.PhotoImage(image2)

    background_label = tk.Label(root, image=background_image)

    background_label.image = background_image

    background_label.place(x=550, y=250)
    
    
    
    label=tk.Label(root,text='''Heart Disease, Diabetes, and Cancer , \n lowering blood pressure and also \n helps in reducing the effects of cardiovascular diseases.

''',font=('Times', 15, 'bold'),width=50,bg="#dbb6e1",fg="black",height=20)
    label.place(x=900,y=200)
    
def Betel():
    image2 =Image.open('betel.jpg')
    image2 =image2.resize((300,300), Image.ANTIALIAS)

    background_image=ImageTk.PhotoImage(image2)

    background_label = tk.Label(root, image=background_image)

    background_label.image = background_image

    background_label.place(x=550, y=250)
    
    
    
    label=tk.Label(root,text='''Schizophrenia--A group of \n eye disorders that can lead\n to vision loss (glaucoma), poor \n digestion, and many other conditions,\n but there is no good scientific \n evidence to support these uses.
''',font=('Times', 15, 'bold'),width=50,bg="#dbb6e1",fg="black",height=20)
    label.place(x=900,y=200)
    
def Curry_Leaf():
    image2 =Image.open('curry.jpeg')
    image2 =image2.resize((300,300), Image.ANTIALIAS)

    background_image=ImageTk.PhotoImage(image2)

    background_label = tk.Label(root, image=background_image)

    background_label.image = background_image

    background_label.place(x=550, y=250)
    
    
    
    label=tk.Label(root,text='''Hair Problems, Depression, Diabetes, Eye Health, Heart Disease
''',font=('Times', 15, 'bold'),width=50,bg="#dbb6e1",fg="black",height=20)
    label.place(x=900,y=200)
    
def Nagadali():
    image2 =Image.open('nagadali.jpg')
    image2 =image2.resize((300,300), Image.ANTIALIAS)

    background_image=ImageTk.PhotoImage(image2)

    background_label = tk.Label(root, image=background_image)

    background_label.image = background_image

    background_label.place(x=550, y=250)
    
    
    
    label=tk.Label(root,text='''Cronic Inflammation, coughs, flatulence
''',font=('Times', 15, 'bold'),width=50,bg="#dbb6e1",fg="black",height=20)
    label.place(x=900,y=200)
    
def Raktachandini():
    image2 =Image.open('rakt.png')
    image2 =image2.resize((300,300), Image.ANTIALIAS)

    background_image=ImageTk.PhotoImage(image2)

    background_label = tk.Label(root, image=background_image)

    background_label.image = background_image

    background_label.place(x=550, y=250)
    
    
    
    label=tk.Label(root,text='''Blood Plates, Crohn's Disease--Swelling of the tissues
''',font=('Times', 15, 'bold'),width=50,bg="#dbb6e1",fg="black",height=20)
    label.place(x=900,y=200)
    
def Wood_Sorel():
    image2 =Image.open('wood.jpg')
    image2 =image2.resize((300,300), Image.ANTIALIAS)

    background_image=ImageTk.PhotoImage(image2)

    background_label = tk.Label(root, image=background_image)

    background_label.image = background_image

    background_label.place(x=550, y=250)
    
   
    
    label=tk.Label(root,text='''Liver and Digestive Disorders
''',font=('Times', 15, 'bold'),width=50,bg="#dbb6e1",fg="black",height=20)
    label.place(x=900,y=200)
    

#################################################################################################################
def window():
    root.destroy()




button1 = tk.Button(frame_alpr, text="Alovera ", command=Alovera,width=20, height=1, font=('times', 15, ' bold '),bg="#00b894",fg="black")
button1.place(x=10, y=10)

button2 = tk.Button(frame_alpr, text="Amla", command=Amla, width=20, height=1, font=('times', 15, ' bold '),bg="#00b894",fg="black")
button2.place(x=10, y=70)

button3 = tk.Button(frame_alpr, text="Betel", command=Betel, width=20, height=1, font=('times', 15, ' bold '),bg="#00b894",fg="black")
button3.place(x=10, y=140)

button4 = tk.Button(frame_alpr, text="Curry_Leaf", command=Curry_Leaf, width=20, height=1,bg="#00b894",fg="black", font=('times', 15, ' bold '))
button4.place(x=10, y=210)

button4 = tk.Button(frame_alpr, text="Nagadali", command=Nagadali,width=20, height=1,bg="#00b894",fg="black", font=('times', 15, ' bold '))
button4.place(x=10, y=280)

button4 = tk.Button(frame_alpr, text="Raktachandini", command=Raktachandini, width=20, height=1,bg="#00b894",fg="black", font=('times', 15, ' bold '))
button4.place(x=10, y=350)

button4 = tk.Button(frame_alpr, text="Wood_sorel", command=Wood_Sorel,width=20, height=1,bg="#00b894",fg="black", font=('times', 15, ' bold '))
button4.place(x=10, y=430)



exit = tk.Button(frame_alpr, text="Exit", command=window, width=15, height=1, font=('times', 15, ' bold '),bg="black",fg="white")
exit.place(x=10, y=500)



root.mainloop()

