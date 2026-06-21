import time
import tkinter as tk


# timer = int(input('Enter Time in Seconds : '))

def countdown(x) :
    if x >= 1 :
        seconds = x % 60
        minutes = int(x / 60) % 60
        hours = int(x / 3600)
        timer_label.config(text = f"{hours :02}:{minutes :02}:{seconds :02}" )
        window.after(1000,countdown,x-1)
        # print(f"{hours :02}:{minutes :02}:{seconds :02}", end='\r')
    else :
        timer_label.config(text="Time's Up")

def timer_start():
    timer = int(entry.get())
    countdown(timer)

window = tk.Tk()
window.title("Timer Project")
window.geometry("300x450")
window.config(bg = "skyblue")
window.resizable(False,False)

timer_label = tk.Label(window,text='00:00:00',
                       bg='green', fg ='pink',
                       font = ('Arial',30))
timer_label.pack()

entry = tk.Entry(window,width = 30)
entry.pack()


start_button = tk.Button(window, text = 'Start', command = timer_start)
start_button.pack()

window.mainloop()




# print('Times Up !!')


