import tkinter as tk
from tkinter import messagebox, filedialog

# Create main window
root = tk.Tk()
root.title("To-Do List")
root.geometry("400x500")

tasks = []

# Functions
def add_task():
    task = task_entry.get()
    if task != "":
        tasks.append(task)
        update_listbox()
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

def delete_task():
    try:
        selected_task = task_listbox.curselection()[0]
        del tasks[selected_task]
        update_listbox()
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to delete!")

def update_listbox():
    task_listbox.delete(0, tk.END)
    for task in tasks:
        task_listbox.insert(tk.END, task)

def save_tasks():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                             filetypes=[("Text Files", "*.txt")])
    if file_path:
        with open(file_path, "w") as f:
            for task in tasks:
                f.write(task + "\n")

def load_tasks():
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file_path:
        with open(file_path, "r") as f:
            loaded_tasks = f.readlines()
            global tasks
            tasks = [task.strip() for task in loaded_tasks]
            update_listbox()

# GUI Elements
task_entry = tk.Entry(root, font=("Arial", 14))
task_entry.pack(pady=10)

add_button = tk.Button(root, text="Add Task", command=add_task, width=15)
add_button.pack(pady=5)

delete_button = tk.Button(root, text="Delete Task", command=delete_task, width=15)
delete_button.pack(pady=5)

save_button = tk.Button(root, text="Save Tasks", command=save_tasks, width=15)
save_button.pack(pady=5)

load_button = tk.Button(root, text="Load Tasks", command=load_tasks, width=15)
load_button.pack(pady=5)

task_listbox = tk.Listbox(root, font=("Arial", 12), width=30, height=10)
task_listbox.pack(pady=20)

# Run the app
root.mainloop()
