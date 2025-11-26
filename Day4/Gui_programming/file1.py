#Gui -> tkinter (Used to make windows based applications0

from tkinter import *

root = Tk()

#Write your program
#Label: to write something
#Entry : to take the input
#Button: to create a button
root.title("Simple Calculator")
root.geometry("500x500")

Label(root,text="My First app").grid(column=0,row=0)
e1 = Entry(root)
e1.grid(column=0,row=1)

e2 = Entry(root)
e2.grid(column=1,row=1)

def addnum():
    a = int(e1.get())
    b = int(e2.get())
    result = a+b
    Label(root,text=result).grid(column=1,row=2)
Button(root,text="Add",command=addnum).grid(column=0,row=2)

def subnum():
    a = int(e1.get())
    b = int(e2.get())
    result = a-b
    Label(root,text=result).grid(column=1,row=3)
Button(root,text="Sub",command=subnum).grid(column=0,row=3)

root.mainloop()
