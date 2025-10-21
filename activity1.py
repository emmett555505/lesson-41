from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("main")

def topwin():
    top = Toplevel()
    top.geometry("180x180")
    top.title("toplevel")

    l2 = Label(top,text="this is a toplevel window")
    l2.pack

    top.mainloop()

L = Label(root,text="this is a root window")
btn = Button(root,text="click here to open another window", command=topwin)

L.pack()
btn.pack()

root.mainloop()