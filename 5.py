import tkinter as tk

def submit_data():
    name = name_entry.get()
    message = message_text.get("1.0", "end-1c")
    print("Name:", name)
    print("Message:", message)

root = tk.Tk()
root.title("Label")
root.geometry("300x300")

name_label = tk.Label(root, text="Enter the name")
name_label.pack()

name_entry = tk.Entry(root, width=30)
name_entry.pack()

message_label = tk.Label(root, text="Enter your message")
message_label.pack()

message_text = tk.Text(root, width=30, height=5)
message_text.pack(pady=5)

submit_button = tk.Button(root, text="Submit", command=submit_data)
submit_button.pack(pady=10)

root.mainloop()
