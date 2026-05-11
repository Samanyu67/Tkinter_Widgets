from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("600x600")

def warning():
    messagebox.showwarning("Alert", "Stop, Virus Detected")

button = Button(root, text = "Begin Scanning", command=warning)

button.place(x=250, y=250)

root.mainloop()