from tkinter import *
from time import strftime

root = Tk()
root.title("Digital clock")
root.geometry("600x300")
root.configure(bg="#0a192f")

def update():
    time_now = strftime('%I:%M:%S %p')
    hour = int(strftime('%H'))

    # Greeting
    if hour < 12:
        greet = "Good Morning "
    elif hour < 18:
        greet = "Good Afternoon "
    else:
        greet = "Good Evening "

    time_label.config(text=time_now)
    greet_label.config(text=greet)

    root.after(1000, update)

# Time label
time_label = Label(root,
                   font=("Courier", 42, "bold"),
                   bg="#0a192f",
                   fg="#64ffda") 
time_label.pack(pady=20)

# Greeting label
greet_label = Label(root,
                    font=("Arial", 18),
                    bg="#0a192f",
                    fg="#ccd6f6")   
greet_label.pack()

update()
root.mainloop()