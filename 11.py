import tkinter as tk

root = tk.Tk()
root.geometry("300x200")

frame = tk.Frame(root, bd=2, relief="ridge")
frame.pack(pady=20)

tk.Label(frame, text="Inside Frame").pack()
tk.Button(frame, text="Click").pack()

root.mainloop()
