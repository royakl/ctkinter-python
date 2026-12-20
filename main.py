#tk inter
import tkinter as x
v=x.Tk()
v.title("royal")
v.geometry("1920x1080")
label=x.Label(v, text = "FIRST NAME", font=("Blackadder ITC",24),fg="#fff",bg="#000",padx=20 , pady=60)
label.pack()
entry=x.Entry(v,font=("Blackadder ITC",24))
entry.pack()
button=x.Button(v,text="mario",font=("Bodoni MT",24)) 
button.pack()
v.mainloop()