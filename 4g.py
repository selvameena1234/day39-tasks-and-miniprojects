import tkinter as tk
root=tk.Tk()
root.title("label")
root.geometry("300x200")

label =tk.Label(root,text="tkinter",font=('arial',30,'bold'),bg="green")
label.grid(row=0, column=0, padx=20, pady=50)
root.mainloop()