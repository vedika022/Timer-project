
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
window.config(bg = "purple")
window.resizable(False,False)

timer_label = tk.Label(window,text='00:00:00',
                       bg='yellow', fg ='purple',
                       font = ('Arial',30))
timer_label.grid(row=2,column=1)

entry = tk.Entry(window,bg='yellow',fg='purple',width='4',font =(30))
entry.grid(row=4,column=1)


start_button = tk.Button(window, text = 'Start', command = timer_start)
start_button.grid(row=5,column=1)

stop_button = tk.Button(window,text ='Stop', command=timer_stop )
stop_button.grid(row=5,column=2)

resume_button = tk.Button(window,text="Resume",command = timer_resume)
resume_button.grid(row=6,column = 2)

reset_button = tk.Button(window, text = 'Reset', command = timer_reset)
reset_button.grid(row=6,column = 1)

window.mainloop()




# print('Times Up !!')
# i want to place the label of 00:00:00 in a circle 

# then i want the input below it center aligned 

# a start button on the left and a stop button on the right


