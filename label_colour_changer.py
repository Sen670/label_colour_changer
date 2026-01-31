from tkinter import *
root = Tk()
root.geometry("500x500")

colours = ["red","blue","green","yellow","purple","pink","black","orange","brown"]

def change_colour(event):
    selected = listbox1.curselection()
    if selected:
        chosencolour = listbox1.get(selected[0])
        label1.config(fg=chosencolour)



label1 = Label(root,text="I can change colours!",font=("Ariel",20))
label1.place(x=120,y=100)
label2 = Label(root,text="Click on the colours to change the colour of the text below!")
label2.place(x=100,y=10)

listbox1 = Listbox(root,height=10)
listbox1.place(x=180,y=200)

for i in colours:
    listbox1.insert(END,i)

listbox1.bind(("<<ListboxSelect>>",change_colour))




root.mainloop()