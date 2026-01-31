import tkinter as tk

root = tk.Tk()
root.geometry("300x200")

tk.Label(root, text="Top").pack(side="top", fill="x")
tk.Label(root, text="Left").pack(side="left")
tk.Label(root, text="Right").pack(side="right")
tk.Button(root, text="Bottom Button").pack(side="bottom", fill="x")

root.mainloop()
