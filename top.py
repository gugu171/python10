from tkinter import *
#
#
#
root = Tk()
root.geometry('400x300')
root.title('main')
#
#
def topwin():
    #
    top = Toplevel()
    top.geometry('180x100')
    top.title('toplevel')
    #
    #
    l2 = Label(top, text='This is toplevel widnwo')
    l2.pack
    #
    top.mainloop()
    #
    #
l = Label(root, text='zis is da rot widnwo')
btn = Button(root, text = 'clik hir to opin nothe widnwo', command=topwin)
#
#
l.pack()
btn.pack()
#
root.mainloop()