import tkinter as tk


def submit():
    username = username_entry.get()
    password = password_entry.get()
    print("Username:", username)
    print("Password:", password)

def reset():
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)

root = tk.Tk()
root.title("Login Form")
root.geometry("300x200")

username_label = tk.Label(root, text="Username")
username_label.grid(row=0, column=0, padx=10, pady=10)

username_entry = tk.Entry(root)
username_entry.grid(row=0, column=1, padx=10, pady=10)

password_label = tk.Label(root, text="Password")
password_label.grid(row=1, column=0, padx=10, pady=10)

password_entry = tk.Entry(root, show="*")
password_entry.grid(row=1, column=1, padx=10, pady=10)

submit_button = tk.Button(root, text="Submit", command=submit)
submit_button.grid(row=2, column=0, padx=10, pady=15)


reset_button = tk.Button(root, text="Reset", command=reset)
reset_button.grid(row=2, column=1, padx=10, pady=15)

root.mainloop()
