import tkinter as tk
import math

def click(x):
    entry.insert(tk.END, x)

def clear():
    entry.delete(0, tk.END)

def delete():
    entry.delete(len(entry.get()) - 1, tk.END)

def calc():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Invalid Syntax")

def sin_fun():
    value = eval(entry.get())
    result = math.sin(math.radians(value))
    entry.delete(0, tk.END)
    entry.insert(tk.END, result)

def cos_fun():
    value = eval(entry.get())
    result = math.cos(math.radians(value))
    entry.delete(0, tk.END)
    entry.insert(tk.END, result)

def tan_fun():
    value = eval(entry.get())
    result = math.tan(math.radians(value))
    entry.delete(0, tk.END)
    entry.insert(tk.END, result)

def cube_fun():
    try:
        value = eval(entry.get())
        result = value ** 3
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Invalid")

sci = 0

def toggle_scientific():
    global sci
    if sci == 0:
        show_scientific_buttons()
        sci = 1
    else:
        hide_scientific_buttons()
        sci = 0

def show_scientific_buttons():
    global sin_btn, cos_btn, tan_btn, cube_btn
    sin_btn = tk.Button(root, text="sin", command=sin_fun, bg="#343434", font=("Arial",20), fg="grey90", bd=0, width=5, height=1)
    cos_btn = tk.Button(root, text="cos", command=cos_fun, bg="#343434", font=("Arial",20), fg="grey90", bd=0, width=5, height=1)
    tan_btn = tk.Button(root, text="tan", command=tan_fun, bg="#343434", font=("Arial",20), fg="grey90", bd=0, width=5, height=1)
    cube_btn = tk.Button(root, text="x³", command=cube_fun, bg="#343434", font=("Arial",20), fg="grey90", bd=0, width=5, height=1)

    sin_btn.grid(row=7, column=0, padx=4, pady=4, ipadx=4, ipady=5)
    cos_btn.grid(row=7, column=1, padx=4, pady=4, ipadx=4, ipady=5)
    tan_btn.grid(row=7, column=2, padx=4, pady=4, ipadx=4, ipady=5)
    cube_btn.grid(row=7, column=3, padx=4, pady=4, ipadx=4, ipady=5)

def hide_scientific_buttons():
    sin_btn.grid_forget()
    cos_btn.grid_forget()
    tan_btn.grid_forget()
    cube_btn.grid_forget()

root = tk.Tk()
root.title("Calculator")
root.resizable(False, False)
root.configure(bg="black")

entry = tk.Entry(root, font=("Arial",28), bg="black", fg="grey90", bd=1, justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=0, pady=1, ipadx=1, ipady=1)

buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]

tk.Button(root, text="Clear", command=clear, font=("Arial",20), bg="#343434", fg="white", bd=4, width=11, height=1).grid(row=1, column=0, columnspan=2, padx=1, pady=1, ipadx=4, ipady=5)
tk.Button(root, text="Delete", command=delete, font=("Arial",20), bg="#343434", fg="white", bd=4, width=11, height=1).grid(row=1, column=2, columnspan=2, padx=1, pady=1, ipadx=4, ipady=5)

tk.Button(root, text="Sci-fy", command=toggle_scientific, font=("Arial",18), bg="#343434", fg="white", bd=4, width=28, height=1).grid(row=2, column=0, columnspan=4, padx=1, pady=1, ipadx=3, ipady=4)

r = 3
c = 0
for i in buttons:
    cmd = calc if i == "=" else lambda x=i: click(x)
    bg1 = "#343434" if i in "+-/*=" else "#36454F"
    tk.Button(root, text=i, command=cmd, font=("Arial",20), bg=bg1, fg="grey90", bd=0, width=5, height=1).grid(row=r, column=c, padx=4, pady=4, ipadx=4, ipady=5)
    c += 1
    if c == 4:
        c = 0
        r += 1

root.mainloop()
