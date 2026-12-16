import tkinter as tk
from tkinter import messagebox

top=tk.Tk()
top.title('Registration form')
top.geometry('350x250')

l1=tk.Label(top,text='Name')
l1.grid(row=0,column=0,padx=10,pady=10)
e1=tk.Entry(top)
e1.grid(row=0,column=1,padx=10,pady=10)

l2=tk.Label(top,text='Roll No')
l2.grid(row=1,column=0,padx=10,pady=10)
e2=tk.Entry(top)
e2.grid(row=1,column=1,padx=10,pady=10)

gender=tk.StringVar(top,value='Male')
l3=tk.Label(top,text='Gender')
l3.grid(row=2,column=0,padx=10,pady=10)

r1=tk.Radiobutton(top,text='Male',variable=gender,value='Male')
r1.grid(row=2,column=1,padx=5)
r2=tk.Radiobutton(top,text='Female',variable=gender,value='Female')
r2.grid(row=2,column=2,padx=5)

Reading=tk.IntVar(value=0)
Swimming=tk.IntVar(value=0)
Dancing=tk.IntVar(value=0)

l4=tk.Label(top,text='Hobbies')
l4.grid(row=3,column=0,padx=10,pady=10)

c1=tk.Checkbutton(top,text='Reading',variable=Reading)
c1.grid(row=3,column=1)
c2=tk.Checkbutton(top,text='Swimming',variable=Swimming)
c2.grid(row=3,column=2)
c3=tk.Checkbutton(top,text='Dancing',variable=Dancing)
c3.grid(row=3,column=3)

Course=tk.StringVar(value='BCA')
l5=tk.Label(top,text='Course')
l5.grid(row=4,column=0)

m=tk.OptionMenu(top,Course,'BCA','BBA','BSC')
m.grid(row=4,column=1,padx=10,pady=10)

def Submit():
    name=e1.get()
    roll=e2.get()
    gen=gender.get()

    messagebox.showinfo('Details',f'name:{name}\nRoll No:{roll}')
button=tk.Button(top,text='Submit',command=Submit)
button.grid(row=5,column=0,columnspan=4,pady=10)

top.mainloop()
