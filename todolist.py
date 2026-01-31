import tkinter as tk 
def add_task(): 
    task = task_entry.get() 
    if task != "": 
        task_listbox.insert(tk.END, task)  
        task_entry.delete(0, tk.END) 
 
 

def delete_task(): 
    try: 
        task_index = task_listbox.curselection()  
        task_listbox.delete(task_index)
    except IndexError: 
        pass   

root = tk.Tk() 
root.title("To-Do List") 
root.geometry("300x300") 
task_label = tk.Label(root, text="Enter a Task:") 
task_label.pack(pady=10) 
task_entry = tk.Entry(root, width=30) 
task_entry.pack(pady=5) 
add_button = tk.Button(root, text="Add Task", command=add_task) 
add_button.pack(pady=5) 
task_listbox = tk.Listbox(root, width=30, height=10) 
task_listbox.pack(pady=4) 
delete_button = tk.Button(root, text="Delete Task", command=delete_task) 
delete_button.pack(pady=5) 
root.mainloop() 