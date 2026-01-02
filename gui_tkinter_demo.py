import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

root = tk.Tk()
root.title("GUI development in python - Tkinter")
root.geometry("900x700")

def on_button_click():
    messagebox.showinfo("Event triggered", "Button Clicked Successfully!")

def exit_app():
    root.quit()

# Menu bar
menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Exit", command=exit_app)
menu_bar.add_cascade(label="File", menu=file_menu)

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About",
                      command=lambda: messagebox.showinfo("About", "Tkinter"))
menu_bar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menu_bar)

# Toolbar (FIXED HERE ✅)
toolbar = tk.Frame(root, bg="lightgrey", relief=tk.RAISED)
btn_toolbar = ttk.Button(toolbar, text="Click Me", command=on_button_click)
btn_toolbar.pack(side=tk.LEFT, padx=2)
toolbar.pack(side=tk.TOP, fill=tk.X)

# Status bar
status_var = tk.StringVar(value="Ready")
status_bar = ttk.Label(root, textvariable=status_var, relief=tk.SUNKEN, anchor=tk.W)
status_bar.pack(side=tk.BOTTOM, fill=tk.X)

# Main frame
main_frame = ttk.Frame(root)
main_frame.pack(pady=10)

label = tk.Label(main_frame, text="Enter your name")
label.grid(row=0, column=0, padx=5, pady=5)

entry = tk.Entry(main_frame)
entry.grid(row=0, column=1, padx=5, pady=5)

button = tk.Button(main_frame, text="Submit", command=on_button_click)
button.grid(row=0, column=2, padx=5, pady=5)

# Widgets
scale = tk.Scale(root, from_=0, to=100, orient=tk.HORIZONTAL, label="Volume")
scale.pack(pady=10)

spinbox = tk.Spinbox(root, from_=-1, to=10)
spinbox.pack(pady=10)

listbox = tk.Listbox(root, height=4)
listbox.insert(1, "Python")
listbox.insert(2, "Java")
listbox.insert(3, "C++")
listbox.pack(pady=10)

combo = ttk.Combobox(root, values=["India", "USA", "UK", "Canada"])
combo.set("Select Country")
combo.pack(pady=10)

columns = ("id", "name", "age")
tree = ttk.Treeview(root, columns=columns, show="headings")
tree.heading("id", text="ID")
tree.heading("name", text="Name")
tree.heading("age", text="Age")
tree.insert("", tk.END, values=(1, "Aishwarya", 25))
tree.insert("", tk.END, values=(2, "Rohit", 30))
tree.pack(pady=10)

canvas = tk.Canvas(root, width=200, height=100, bg="white")
canvas.create_line(10, 10, 200, 10, fill="blue", width=2)
canvas.create_rectangle(50, 50, 150, 120, outline="red", fill="yellow", width=2)
canvas.pack(pady=10)

root.mainloop() 