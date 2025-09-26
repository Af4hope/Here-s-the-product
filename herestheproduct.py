from tkinter import *

window = Tk()
window.title("Multiply Two Numbers")
window.geometry("300x200")

# Labels and Entries for numbers
Label(window, text="Enter First Number:").pack()
num1 = Entry(window)
num1.pack()

Label(window, text="Enter Second Number:").pack()
num2 = Entry(window)
num2.pack()

# Label to show result
result_lbl = Label(window, text="")
result_lbl.pack()

# Function to multiply
def multiply():
    try:
        res = int(num1.get()) * int(num2.get())
        result_lbl.config(text=f"Result: {res}")  # Show result in label
    except:
        result_lbl.config(text="Enter valid integers!")

# Button
Button(window, text="Multiply", command=multiply).pack()

window.mainloop()
