import tkinter as tk
root=tk.Tk()
root.title("label")
root.geometry("300x200")

label =tk.Label(root,text="tkinter",font=('arial',30,'bold'),bg="green")
label.pack(pady=16)
root.mainloop()