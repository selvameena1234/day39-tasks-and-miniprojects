import tkinter as tk

root = tk.Tk()
root.geometry("300x200")

tk.Label(root, text="Name").place(x=20, y=30)
tk.Entry(root).place(x=80, y=30)

tk.Button(root, text="Submit").place(x=100, y=80)

root.mainloop()
