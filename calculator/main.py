import customtkinter

app=customtkinter.CTk()
app.title=("calculator")
displaytext=""

textlabel=customtkinter.CTkLabel(app,text=displaytext,font=("Blackadder ITC",32))
textlabel.pack(pady=(60,0))

def displayFn(val):
    global displaytext
    displaytext+=val
    textlabel.configure(text=displaytext)

def calculate():


    global displaytext 
    try:
        result = eval(displaytext)
        displaytext=str(result)
        textlabel.configure(text=displaytext)
    except Exception:
        textlabel.configure(text="error")
        diplaytext=""

def backbtnFn():
    global displaytext
    displaytext = displaytext[:-1]
    textlabel.configure(text=displaytext)



def clearallfuction():
    global displaytext
    displaytext=""
    textlabel.configure(text=displaytext)



upframe=customtkinter.CTkFrame(app,fg_color="transparent")


upframe.grid_columnconfigure((0,1),weight=1)
upframe.pack(fill="x")


downframe=customtkinter.CTkFrame(app,fg_color="transparent")
downframe.grid_columnconfigure((0,1,2,3),weight=1)
downframe.pack(fill="x")

def createupbuttom(btnname,btnVal,rowVal,columnVal,actionfunction):
    btnname=customtkinter.CTkButton(master=upframe,text=btnVal,corner_radius=50,command=actionfunction)
    btnname.grid(
        row=rowVal,
        column=columnVal,
        padx="30",
        pady="30",
        sticky="ew"
    )



def createbutton(btnName,btnVal,rowVal,columnVal):
    btnname=customtkinter.CTkButton(master=downframe,text=btnVal,corner_radius=50,command= (lambda:displayFn(btnVal)) if btnVal!="="
        else calculate,  )
    btnname.grid(
        row=rowVal,
        column=columnVal,
        padx="30",
        pady="40",
        sticky="ew"
    )

createupbuttom("btnAC","AC",0,0,clearallfuction)
createupbuttom("btnbackg","🔙",0,1,backbtnFn)





#first row
createbutton("btn7","7",0,0)
createbutton("btn8","8",0,1)
createbutton("btn9","9",0,2)
createbutton("btn/","/",0,3)

#second row
createbutton("btn7","4",1,0)
createbutton("btn8","5",1,1)
createbutton("btn9","6",1,2)
createbutton("btn*","*",1,3)

#third row
createbutton("btn7","1",2,0)
createbutton("btn8","2",2,1)
createbutton("btn9","3",2,2)
createbutton("btn*","+",2,3)

#last row
createbutton("btn.",".",3,0)
createbutton("btn0","0",3,1)
createbutton("btn-","-",3,2)
createbutton("btn=","=",3,3)

def handle_key(event):
    if event.char.isdigit():
        displayFn(event.char)

    if event.char=="+":
            displayFn(event.char)
    if event.char=="=":
            calculate   ()
    if event.char=="-":
            displayFn(event.char)
    if event6.char=="/":
            displayFn(event.char)
    
app.bind("<Key>",handle_key)

app.mainloop()
