from tkinter import *
from data import paragraphs
import random
second=60
text = None
input = ""

para = random.choice(paragraphs)
window = Tk()
window.title("Typing Test")
window.minsize(width=500, height=500)
window.config(padx=50, pady=30)

def timer(second) :
    global input

    if second>=10 :
        label0.config(text=f"00:{second}")
        window.after(1000, timer, second-1)
    elif second in range(1,10) :
        window.after(1000, timer, second - 1)
        zero_second=f'0{second}'
        label0.config(text=f"00:{zero_second}")
    elif second == 0:
        input = text.get("1.0", END)
        window.destroy()
        para_list = para.split()
        input_list = input.split()

        correct = 0
        for i in range(len(input_list) ):
            if para_list[i] == input_list[i]:
                correct += 1

        print(f"Your score is {correct} words per minute.")

def action():
    global text
    button.destroy()
    text = Text(height=16, width=480, font=10)
    text.focus()
    text.pack()
    timer(second)

button = Button(text="Start", command=action)
button.pack()

label = Label(text=para, font=('utopia', 15, 'bold'), wraplength=1200)
label.pack()

label1 = Label(text="Write down the above passage", pady=30, font=9)
label1.pack()

label0 = Label(text=f"")
label0.pack()

window.mainloop()