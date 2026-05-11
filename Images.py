from tkinter import *
from PIL import Image, ImageTk

root = Tk()
root.title("Image")
root.geometry('500x500')

upload = Image.open("Python_Pic_Car.jpg")
image = ImageTk.PhotoImage(upload)

label = Label(root, image = image, height=250, width=250)
label.place(x=50, y=0)

label1 = Label(root, text = "Hello")
label1.place(x=150, y=252)

root.mainloop()