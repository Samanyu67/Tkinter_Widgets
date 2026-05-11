from tkinter import *

root = Tk()
root.geometry("700x700")
root.title("Hi")

def topwin():
    toplvl = Toplevel()
    toplvl.geometry("350x350")
    toplvl.title("Bye")
    label = Label(toplvl, text="See you later")
    label.pack()

    toplvl.mainloop()

label1 = Label(root, text="How, are you")
button = Button(root, text="Click to say bye", command=topwin)
label1.pack()
button.pack()

root.mainloop()