import customtkinter

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("blue")

app = customtkinter.CTk()
app.geometry("400x350")


app_title = customtkinter.CTkLabel(
    master=app, text="Countdown Timer", font=("Arial", 16, "bold")
)
app_title.pack(pady=(60, 5))

remaining_time = 10  # set the remaining time in second
initial_time = 10
is_running = False
timer_job = None


timer_label = customtkinter.CTkLabel(
    master=app,
    text=f"{remaining_time//60:02d}:{remaining_time%60:02d}",
    font=("Arial", 64),
)
timer_label.pack()


def update_display():
    global remaining_time
    seconds = remaining_time % 60
    minutes = remaining_time // 60

    timer_label.configure(text=f"{minutes:02d}:{seconds:02d}")


def countdown():
    global remaining_time, is_running, timer_job

    if not is_running:
        return

    if remaining_time > 0:
        remaining_time -= 1
        update_display()
        timer_job = app.after(1000, countdown)

    else:
        timer_label.configure(text_color="red")
        is_running = False


def start_timer():
    global is_running

    is_running = True
    countdown()

    if not is_running:
        return


def pause_timer():
    global is_running, timer_job

    if not is_running:
        return

    is_running = False

    if timer_job is not None:
        app.after_cancel(timer_job)
        timer_job = None


def reset_timer():
    global remaining_time, initial_time, timer_job, is_running
    is_running = False

    if timer_job is not None:
        app.after_cancel(timer_job)
        timer_job = None

    remaining_time = initial_time
    timer_label.configure(text_color="white")
    update_display()


button_frame = customtkinter.CTkFrame(app)
button_frame.grid_columnconfigure((0, 1, 2), weight=1)
button_frame.pack(pady=(10, 0))

start_button = customtkinter.CTkButton(
    button_frame, text="Start", fg_color="green", command=start_timer
)
start_button.grid(row=0, column=0, padx=5)

pause_button = customtkinter.CTkButton(
    button_frame, text="Pause", fg_color="blue", command=pause_timer
)
pause_button.grid(row=0, column=1, padx=5)

reset_button = customtkinter.CTkButton(
    button_frame, text="Reset", fg_color="red", command=reset_timer
)
reset_button.grid(row=0, column=2, padx=5)
app.mainloop()