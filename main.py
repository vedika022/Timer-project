
import tkinter as tk


# timer = int(input('Enter Time in Seconds : '))
after_id = None
remaining_time = 0
is_running = False

def timer_reset():
    global is_running,remaining_time,after_id

    if after_id:
        window.after_cancel(after_id)
        after_id = None
    remaining_time = 0
    is_running = False
    entry.config(state = 'normal')
    entry.delete(0,tk.END)
    timer_label.config(text="00:00:00")

def timer_resume():
    global remaining_time
    if remaining_time > 0 and is_running == False :
        countdown(remaining_time)

def timer_stop() :
    global after_id,is_running
    if after_id:
        window.after_cancel(after_id)
        after_id = None
    is_running = False

def countdown(x) :
    global after_id,remaining_time,is_running
    remaining_time = x
    is_running = True

    if x >= 1 :
        seconds = x % 60
        minutes = int(x / 60) % 60
        hours = int(x / 3600)
        timer_label.config(text = f"{hours :02}:{minutes :02}:{seconds :02}" )
        after_id = window.after(1000,countdown,x-1)
        # print(f"{hours :02}:{minutes :02}:{seconds :02}", end='\r')
    else :
        timer_label.config(text="Time's Up")
        is_running = False
        entry.config(state= 'normal')

def timer_start():
    global is_running
    if is_running :
        return

    timer = int(entry.get())
    entry.config(state = 'disabled')
    countdown(timer)

window = tk.Tk()
window.title("Timer Project")
window.geometry("300x450")
window.config(bg = "#2C3E50")
window.resizable(False,False)

main_frame = tk.Frame(window, bg="#2C3E50",bd = 3, relief = 'ridge')
main_frame.place(relx=0.5, rely=0.5, anchor="center")

timer_label = tk.Label(main_frame,text='00:00:00',
                       bg='#34495E', fg ='#ECF0F1',
                       font = ('Arial',30),width=10,pady=15)
timer_label.grid(row=0, column=0, columnspan=2, pady=(40, 30))

entry = tk.Entry(main_frame,bg='#ECF0F1',fg='#2C3E50',width='4',font =(30),justify='center')
entry.grid(row=1, column=0, columnspan=2, pady=20)


start_button = tk.Button(main_frame, bg = "#27AE60",text = 'Start', command = timer_start)
start_button.grid(row=2, column=0, padx=10, pady=10)

stop_button = tk.Button(main_frame,text ='Stop', bg ='#E74C3C', command=timer_stop )
stop_button.grid(row=2, column=1, padx=10, pady=10)

resume_button = tk.Button(main_frame,text="Resume",bg = '#3498DB' ,command = timer_resume)
resume_button.grid(row=3, column=0, padx=10, pady=10)

reset_button = tk.Button(main_frame, text = 'Reset',bg = '#F39C12' , command = timer_reset)
reset_button.grid(row=3, column=1, padx=10, pady=10)

window.mainloop()




# print('Times Up !!')



