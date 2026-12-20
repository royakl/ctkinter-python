import customtkinter

customtkinter.set_default_color_theme("gold")

app=customtkinter.CTk()
app.geometry("1400x1000")

count=0

count_label=customtkinter.CTkLabel(master=app,text=str(count),font=("Blackadder ITC",24))
count_label.pack(pady=(60,0))


def increase():
    global count
    count=count+1
    count_label.configure(text=str(count))


def decrease():
    global count
    count=count-1
    count_label.configure(text=str(count))

def reset():
    global count
    count=0
    count_label.configure(text=str(count))

btnframe=customtkinter.CTkFrame(master=app, fg_color="transparent")
btnframe.grid_columnconfigure((0,1,2),weight=2)
btnframe.pack(fill="x", pady=(80,0))

btnIncrease= customtkinter.CTkButton(master=btnframe,text="Increase",command=increase)
btnIncrease.grid(row=0,column=0)


btndecrease= customtkinter.CTkButton(master=btnframe,text="Decrease",command=decrease)
btndecrease.grid(row=0,column=1)

btnreset= customtkinter.CTkButton(master=btnframe,text="reset",command=reset)
btnreset.grid(row=0,column=2)
app.mainloop()

