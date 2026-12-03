from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
#
#
#
#
root = Tk()
root.title('fenomeno canterbury')
root.configure(bg='light blue')
root.geometry('650x400')
#
#
#
#
upload = Image.open('app_img.jpg')
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)
#
label = Label(root, image=image, bg='light blue')
label.place(x=180, y=20)
#
label1 = Label(
    root,
    text='herro dere wilkommen to fenomeno canterbury pliaypctaion ',
    bg = 'light blue'
)
label1.place(relx=0.5, y=340, anchor=CENTER)
#
#
#
#
def msg():
    MsgBox = messagebox.showinfo(
        'alert'
        'is the you canterburying to want the fenomeno?'
    )
    if MsgBox == 'ok':
        topwin()
#
#
#
#
button1 = Button(
    root,
    text='letu getu tart',
    command=msg,
    bg = 'brown',
    fg='white'
)
button1.place(x=260,y=360)
#
#
#
#
def topwin():
    top= Toplevel()
    top.title('fenomenos cantulatorium')
    top.configure(bg='light grey')
    top.geometry('600x350+50+50')
#
    label = Label(top, text='plesu entiru totilu amnoutu', bg='light grey')
    entry = Entry(top)
    #
    lbl = Label(
        top,
        text='hir numbir notings for ech fenomeno',
        bg = 'light grey'
    )

    l1 = Label(top, text='50', bg='light grey')
    l2 = Label(top, text='20', bg='light grey')
    l3 = Label(top, text='10', bg='light grey')
    #
    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
    #
    #
    #
    #
    def calculator():
        try:
            amount = int(entry.get())
            #
            note50 = amount // 50
            amount%= 50
            #
            note20 = amount // 20
            amount %= 20
            #
            note10 = amount // 10
            #
            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)
            #
            t1.insert(END, str(note50))
            t2.insert(END, str(note20))
            t3.insert(END, str(note10))
            #
        except ValueError:
            messagebox.showerror("Erro", "Pls enrjer vapdi nuember")
    #
    btn = Button(
        top,
        text='Culculute',
        command=calculator,
        bg='brown',
        fg='white'
    )
    #
    #
    #
    #
    label.place(x=230,y=50)
    entry.place(x=200,y=80)
    btn.place(x=240, y=120)
    #
    lbl.place(x=140, y=170)
    #
    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)
    #
    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)
    #
    top.mainloop()
    #
    #
    #
    #
root.mainloop()