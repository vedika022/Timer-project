
import tkinter as tk
from tkinter import ttk
import pygame

# initialize the mixer
pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("music.mp3")
# globals
after_id = None
remaining_time = 0
is_running = False
total_time = 0



def timer_reset():
    global is_running,remaining_time,after_id

    if after_id:
        window.after_cancel(after_id)
        after_id = None 

    pygame.mixer.music.stop()
    remaining_time = 0
    is_running = False
    set_entry_state('normal')

    # progress['value'] = 0
    canvas.itemconfig(progress_arc,extent=0)

    entry_hours.delete(0,tk.END)
    entry_minutes.delete(0,tk.END)
    entry_seconds.delete(0,tk.END)

    stop_music_button.config(state ='disabled')

    canvas.itemconfig(timer_text,text="00:00:00")
    stop_button.config(state='disabled')
    start_button.config(state='normal')
    resume_button.config(state='disabled')
    reset_button.config(state = 'disabled')

def timer_resume():
    global remaining_time
    if remaining_time > 0 and is_running == False :
        countdown(remaining_time)

def timer_stop() :
    global after_id,is_running
    resume_button.config(state='normal')
    if after_id:
        window.after_cancel(after_id)
        after_id = None
    is_running = False

def countdown(x) :
    global after_id,remaining_time,is_running,total_time
    remaining_time = x
    is_running = True
    resume_button.config(state ='disabled')
    stop_button.config(state='normal')
    start_button.config(state ='disabled')
    reset_button.config(state='normal')
    stop_music_button.config(state= 'disabled')

    if x > 0 :
        display_int = int(x)
        seconds = display_int % 60
        minutes = display_int // 60 % 60
        hours = display_int // 3600
        canvas.itemconfig(timer_text,text = f"{hours :02}:{minutes :02}:{seconds :02}" )
        # progress['value'] =total_time -x 
        after_id = window.after(50,countdown,x-0.05)
        percentage = x / total_time
        angle = percentage * 360
        canvas.itemconfig(progress_arc,extent=-angle)
        # print(f"{hours :02}:{minutes :02}:{seconds :02}", end='\r')
        # if x > 0:
        #     after_id = window.after(1000, countdown, x - 1)
    else :
        # window.bell()
        # winsound.Beep(1000,1000)
        pygame.mixer.music.play(-1)
        # progress["value"] = total_time

        canvas.itemconfig(timer_text,text="00:00:00")
        is_running = False
        set_entry_state('normal')

        entry_hours.delete(0,tk.END)
        entry_minutes.delete(0,tk.END)
        entry_seconds.delete(0,tk.END)

        stop_music_button.config(state = 'normal')

        stop_button.config(state='disabled')
        reset_button.config(state='disabled')
        start_button.config(state='normal')


def timer_start():
    global is_running,total_time

    if is_running :
        return
    pygame.mixer.music.stop()

    try:
        hours = int(entry_hours.get() or 0)
        minutes = int(entry_minutes.get() or 0)
        seconds = int(entry_seconds.get() or 0)

        if minutes not in range(60) or seconds not in range(60):
            raise ValueError

        total_seconds = (hours * 3600) + (minutes * 60) + seconds

        if total_seconds <= 0:
            raise ValueError

    except ValueError:
        canvas.itemconfig(timer_text,text="Invalid Input")
        return
    total_time = total_seconds
    # total_time_for_arc = total_seconds * 1000

    # progress['maximum']=total_time
    # progress['value'] = 0
    set_entry_state('disabled')
    # progress_arc_animation(total_time_for_arc)
    countdown(total_seconds)
    

# def progress_arc_animation(y):
#     for i in range(y) :
#         percentage = i//y
#         angle = percentage * 360
#         canvas.itemconfig(progress_arc,extent=-angle)

def set_entry_state(state) :
    entry_seconds.config(state = state)
    entry_minutes.config(state=state)
    entry_hours.config(state=state)

def stop_music():
    pygame.mixer.music.stop()
    stop_music_button.config(state = 'disabled')


window = tk.Tk()
window.title("Timer Project")
window.geometry("400x650")
window.config(bg = "#220656")
# window.resizable(False,False)

main_frame = tk.Frame(window, bg="#331561",bd = 10, relief = 'ridge')
main_frame.place(relx=0.5, rely=0.5, anchor="center")
main_frame.columnconfigure(0, weight=1)
main_frame.columnconfigure(1, weight=1)


# timer_label = tk.Label(canvas,text='00:00:00',
#                        bg="#521170", fg ="#C9B4E1",
#                        font = ('Arial',30),width=10,pady=15)
# timer_label.grid(row=0, column=0, columnspan=3, pady=(40, 30))

entry_frame = tk.Frame(main_frame,bg="#521170", bd = 3,relief = 'ridge')
entry_frame.grid(row=1, column=0, columnspan=2, pady=10, padx=20, sticky="ew")
entry_frame.columnconfigure(0, weight = 2)
entry_frame.columnconfigure(1, weight = 1)
entry_frame.columnconfigure(2, weight = 2)
entry_frame.columnconfigure(3, weight = 1)
entry_frame.columnconfigure(4, weight = 2)

entry_hours = tk.Entry(entry_frame,bg="#C9B4E1",fg="#521170",width='2',font =(30),justify='center')
entry_hours.grid(row=0, column=0, pady=10, padx=(10, 2), sticky="ew")

entry_minutes = tk.Entry(entry_frame,bg="#C9B4E1",fg="#521170",width='2',font =(30),justify='center')
entry_minutes.grid(row=0, column=2, pady=10, padx=2, sticky="ew")

entry_seconds = tk.Entry(entry_frame,bg="#C9B4E1",fg="#521170",width='2',font =(30),justify='center')
entry_seconds.grid(row=0, column=4, pady=10, padx=(2, 10), sticky="ew")

lbl_colon1 = tk.Label(entry_frame, text=":", bg="#521170", fg="#C9B4E1", font=('Arial', 20))
lbl_colon1.grid(row=0, column=1, pady=10, sticky="ew")
lbl_colon2 = tk.Label(entry_frame, text=":", bg="#521170", fg="#C9B4E1", font=('Arial', 20))
lbl_colon2.grid(row=0, column=3, pady=10, sticky="ew")

start_button = tk.Button(main_frame, bg = "#46CC0C",text = 'Start', command = timer_start)
start_button.grid(row=2, column=0, padx=10, pady=10)

stop_button = tk.Button(main_frame,text ='Stop', bg ="#D71919", state= 'disabled',command=timer_stop )
stop_button.grid(row=2, column=1, pady=10,padx=10)

resume_button = tk.Button(main_frame,text="Resume",bg = "#2076D2" ,state= 'disabled',command = timer_resume)
resume_button.grid(row=3, column=0 ,padx=10, pady=10)

reset_button = tk.Button(main_frame, text = 'Reset',bg = "#CAA314",state= 'disabled' , command = timer_reset)
reset_button.grid(row=3, column=1, padx=10, pady=10)

style = ttk.Style()

style.theme_use('clam')  # Important: allows color customization

style.configure(
    "Cute.Horizontal.TProgressbar",
    troughcolor="#521170",   # background of the bar
    background="#E39FF6",    # filled portion
    thickness=40             # height of the bar
)

# progress=ttk.Progressbar(main_frame,orient='horizontal',length=250,mode='determinate', style="Cute.Horizontal.TProgressbar")
# progress.grid(row=5, column=0, columnspan=2, pady=20,padx = 10)

stop_music_button =  tk.Button(main_frame,bg="#C9B4E1",fg='#521170',text = 'Stop the Music',command = stop_music,state = 'disabled')
stop_music_button.grid(row = 4,column = 0, columnspan = 4,pady=20)

canvas = tk.Canvas(
    main_frame,
    width=250,
    height=250,
    bg="#331561",
    highlightthickness=0
)

canvas.create_oval(
    20, 20, 230, 230,
    outline="#521170",
    width=15
)

canvas.grid(row=0, column=0, columnspan=2)

progress_arc = canvas.create_arc(
    20, 20, 230, 230,
    start=90,
    extent=360,
    style="arc",
    outline="#E39FF6",
    width=15
)

timer_text = canvas.create_text(
    125, 125,
    text="00:00:00",
    fill="#C9B4E1",
    font=("Arial", 28, "bold")
)


window.mainloop()




# print('Times Up !!')



