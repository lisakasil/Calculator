# Import the required module
import tkinter as tk
from tkinter import StringVar

# Create main window
main_window = tk.Tk()
# Set up the size
main_window.geometry("312x324")
# Name it
main_window.title("My_Calculator")

# Global variables
expression = ""
input_text = StringVar()

# Create button functions
def btnclick(item):
    global expression
    expression = expression + str(item)
    input_text.set(expression)

# Create clear function
def btnclear():
    global expression
    expression = ""
    input_text.set("")

# Create evaluation function
def btnequal():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = ""
    except:
        input_text.set("Error")
        expression = ""

# Create frames to organize the widgets
# Top frame
input_frame = tk.Frame(main_window, width=312, height=50, bd=0, highlightbackground="black",
                       highlightcolor="black", highlightthickness=1)
# Pack the frame
input_frame.pack(side="top")

# Entry widget
input_field = tk.Entry(input_frame, font=("arial", 18, "bold"), textvariable=input_text,
                       width=50, bg="#eee", bd=0, justify="right")
# Position the widget into the corresponding frame
input_field.grid(row=0, column=0)
input_field.pack(ipady=10)

# Create frame for buttons
btnsframe = tk.Frame(main_window, width=312, height=272.5, bg="gray")
btnsframe.pack()

# Create the Clear button
btnclearing = tk.Button(btnsframe, text="Clear", fg="black", width=32, height=3, bd=0, bg="#eee",
                        cursor="hand2", command=btnclear)
# Position the Clear button in the grid
btnclearing.grid(row=0, column=0, columnspan=3, padx=1, pady=1)

# Create the Divide button
btndiv = tk.Button(btnsframe, text="/", fg="black", width=10, height=3, bd=0, bg="#eee",
                   cursor="hand2", command=lambda: btnclick("/"))
# Position the Divide button
btndiv.grid(row=0, column=3, padx=1, pady=1)

# Next row contains 4 buttons; 7, 8, 9, and an asterisk (*)
tk.Button(btnsframe, text="7", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btnclick(7)).grid(row=1, column=0, padx=1, pady=1)
tk.Button(btnsframe, text="8", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btnclick(8)).grid(row=1, column=1, padx=1, pady=1)
tk.Button(btnsframe, text="9", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btnclick(9)).grid(row=1, column=2, padx=1, pady=1)
tk.Button(btnsframe, text="*", fg="black", width=10, height=3, bd=0, bg="#eee",
          cursor="hand2", command=lambda: btnclick("*")).grid(row=1, column=3, padx=1, pady=1)

# Next row contains 4 buttons; 4, 5, 6, and a dash for subtraction (-)
tk.Button(btnsframe, text="4", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btnclick(4)).grid(row=2, column=0, padx=1, pady=1)
tk.Button(btnsframe, text="5", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btnclick(5)).grid(row=2, column=1, padx=1, pady=1)
tk.Button(btnsframe, text="6", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btnclick(6)).grid(row=2, column=2, padx=1, pady=1)
tk.Button(btnsframe, text="-", fg="black", width=10, height=3, bd=0, bg="#eee",
          cursor="hand2", command=lambda: btnclick("-")).grid(row=2, column=3, padx=1, pady=1)

# Next row contains 4 buttons; 1, 2, 3, and a plus sign for addition (+)
tk.Button(btnsframe, text="1", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btnclick(1)).grid(row=3, column=0, padx=1, pady=1)
tk.Button(btnsframe, text="2", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btnclick(2)).grid(row=3, column=1, padx=1, pady=1)
tk.Button(btnsframe, text="3", fg="black", width=10, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btnclick(3)).grid(row=3, column=2, padx=1, pady=1)
tk.Button(btnsframe, text="+", fg="black", width=10, height=3, bd=0, bg="#eee",
          cursor="hand2", command=lambda: btnclick("+")).grid(row=3, column=3, padx=1, pady=1)

# The bottom row contains 3 buttons; 0, period, and an equals sign (=)
tk.Button(btnsframe, text="0", fg="black", width=21, height=3, bd=0, bg="#fff",
          cursor="hand2", command=lambda: btnclick(0)).grid(row=4, column=0, columnspan=2, padx=1, pady=1)
tk.Button(btnsframe, text=".", fg="black", width=10, height=3, bd=0, bg="#eee",
          cursor="hand2", command=lambda: btnclick(".")).grid(row=4, column=2, padx=1, pady=1)
tk.Button(btnsframe, text="=", fg="black", width=10, height=3, bd=0, bg="#eee",
          cursor="hand2", command=btnequal).grid(row=4, column=3, padx=1, pady=1)

main_window.mainloop()