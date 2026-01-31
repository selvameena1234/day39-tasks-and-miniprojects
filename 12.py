import tkinter as tk

root = tk.Tk()
root.geometry("300x200")

tk.Label(root, text="Username").pack(anchor="w")
tk.Entry(root).pack(fill="x")

tk.Button(root, text="Login").pack(side="left", padx=10)
tk.Button(root, text="Cancel").pack(side="right", padx=10)

root.mainloop()
