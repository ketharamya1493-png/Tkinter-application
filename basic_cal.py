import tkinter as tk

# ---------- Functions ----------
def press(val):
    entry.insert(tk.END, val)

def clear_all():
    entry.delete(0, tk.END)

def clear_one():
    text = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, text[:-1])

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# ---------- Window ----------
root = tk.Tk()
root.title("Basic Calculator")
root.geometry("340x520")
root.configure(bg="#2b2b2b")

# ---------- Display ----------
entry = tk.Entry(
    root,
    font=("Digital-7", 30),
    bg="#cfd8dc",
    fg="black",
    bd=10,
    relief=tk.SUNKEN,
    justify="right"
)
entry.pack(fill="x", padx=10, pady=10)

frame = tk.Frame(root, bg="#2b2b2b")
frame.pack()

btn = {
    "font": ("Arial", 14),
    "width": 6,
    "height": 2,
    "bd": 1
}

# ---------- Row 1 ----------
tk.Button(frame, text="OFF", command=root.destroy, **btn).grid(row=0, column=0)
tk.Button(frame, text="÷", command=lambda: press("/"), **btn).grid(row=0, column=3)

# ---------- Numbers ----------
nums = [
    ("7",1,0), ("8",1,1), ("9",1,2),
    ("4",2,0), ("5",2,1), ("6",2,2),
    ("1",3,0), ("2",3,1), ("3",3,2)
]

for (t,r,c) in nums:
    tk.Button(frame, text=t, command=lambda x=t: press(x), **btn).grid(row=r, column=c)

# ---------- Operators ----------
tk.Button(frame, text="+", command=lambda: press("+"), **btn).grid(row=1, column=3)
tk.Button(frame, text="×", command=lambda: press("*"), **btn).grid(row=2, column=3)
tk.Button(frame, text="−", command=lambda: press("-"), **btn).grid(row=3, column=3)

# ---------- Bottom ----------
tk.Button(frame, text="AC", bg="#e57373", fg="white",
          command=clear_all, **btn).grid(row=4, column=0)

tk.Button(frame, text="0", command=lambda: press("0"), **btn).grid(row=4, column=1)
tk.Button(frame, text=".", command=lambda: press("."), **btn).grid(row=4, column=2)

tk.Button(frame, text="C", bg="#ef9a9a", fg="white",
          command=clear_one, **btn).grid(row=5, column=0)

# ---------- Equal (Big Blue Button) ----------
tk.Button(
    frame, text="=",
    bg="#1e88e5", fg="white",
    font=("Arial", 18),
    width=6, height=5,
    command=calculate
).grid(row=4, column=3, rowspan=2)

root.mainloop()
