import tkinter as tk
import math

# ---------------- Functions ----------------
def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        expression = entry.get()
        expression = expression.replace("π", str(math.pi))
        expression = expression.replace("e", str(math.e))
        expression = expression.replace("√", "math.sqrt")
        expression = expression.replace("sin", "math.sin")
        expression = expression.replace("cos", "math.cos")
        expression = expression.replace("tan", "math.tan")
        expression = expression.replace("log", "math.log10")
        expression = expression.replace("ln", "math.log")

        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def factorial():
    try:
        value = int(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, math.factorial(value))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("420x520")
root.configure(bg="white")

entry = tk.Entry(root, font=("Arial", 22), bd=8, relief=tk.RIDGE, justify="right")
entry.pack(fill="x", padx=10, pady=10)

btns = [
    ["sin", "cos", "tan", "log"],
    ["ln", "√", "x^y", "x!"],
    ["π", "e", "(", ")"],
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
    ["AC"]
]

frame = tk.Frame(root, bg="white")
frame.pack()

for row in btns:
    row_frame = tk.Frame(frame, bg="white")
    row_frame.pack()
    for btn in row:
        if btn == "=":
            tk.Button(row_frame, text=btn, width=22, height=2,
                      bg="#1a73e8", fg="white", font=("Arial", 14),
                      command=calculate).pack(side="left", padx=3, pady=3)
        elif btn == "AC":
            tk.Button(row_frame, text=btn, width=46, height=2,
                      bg="#d93025", fg="white", font=("Arial", 14),
                      command=clear).pack(padx=3, pady=3)
        elif btn == "x!":
            tk.Button(row_frame, text=btn, width=10, height=2,
                      font=("Arial", 14),
                      command=factorial).pack(side="left", padx=3, pady=3)
        elif btn == "x^y":
            tk.Button(row_frame, text=btn, width=10, height=2,
                      font=("Arial", 14),
                      command=lambda: click("**")).pack(side="left", padx=3, pady=3)
        else:
            tk.Button(row_frame, text=btn, width=10, height=2,
                      font=("Arial", 14),
                      command=lambda b=btn: click(b)).pack(side="left", padx=3, pady=3)

root.mainloop()