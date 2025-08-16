from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk

window=Tk()
window.title("DENOMINATION COUNTER")
window.configure(bg="light blue")
window.geometry("650x440")
upload=Image.open("bank.jpg")
upload=upload.resize((300,300))
image=ImageTk.PhotoImage(upload)

label=Label(window,image=image,bg="light blue")
label.place(x=180,y=20)
label1=Label(window,text="Heyy!! Welcome to DENOMINATION COUNTER",bg="dark blue")
label1.place(relx=0.5,y=340,anchor=CENTER)

def message():
    messagebox1=messagebox.showinfo("Alert","Do you want to calculate denomination count ?")
    if messagebox1=="ok":
        Toplevel1()
button1=Button(window,text="Let's get started !!",command=message,bg="pink",fg="light pink")
button1.place(x=260,y=360)
def Toplevel1():
    top1=Toplevel()
    top1.title("MAIN PAGE")
    top1.configure(bg="grey")
    top1.geometry("600x450")
    l1=Label(top1,text="enter your total amount")
    entry=Entry(top1)
    l2=Label(top1,text='Here are the number of notes for each denomination')
    l3=Label(top1,text="2000")
    l4=Label(top1,text="1000")
    l5=Label(top1,text="500")
    l6=Label(top1,text="100")
    e1=Entry(top1)
    e2=Entry(top1)
    e3=Entry(top1)
    e4=Entry(top1)
    def calculator():
        amount=int(entry.get())
        n2000=amount//2000
        amount%=2000
        n1000=amount//1000
        amount%=1000
        n500=amount//500
        amount%=500
        n100=amount//100
        amount%=100
        e1.delete(0,END)
        e2.delete(0,END)
        e3.delete(0,END)
        e4.delete(0,END)
        e1.insert(END,str(n2000))
        e2.insert(END,str(n1000))
        e3.insert(END,str(n500))
        e4.insert(END,str(n100))
    button=Button(top1,text="calculate Now", command=calculator)

    l1.place(x=230,y=50)
    entry.place(x=200,y=8)
    button.place(x=240,y=120)
    l2.place(x=140,y=170)
    l3.place(x=180,y=200)
    l4.place(x=180,y=230)
    l5.place(x=180,y=260)
    l6.place(x=180,y=290)
    e1.place(x=270,y=200)
    e2.place(x=270,y=230)
    e3.place(x=270,y=260)
    e4.place(x=270,y=290)

    top1.mainloop()

window.mainloop()

    

    
        
        


