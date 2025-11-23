import tkinter as tk
from tkinter import messagebox
import os
import pickle


class Taskmanager:
    def __init__(self, root):
        self.root = root
        self.root.title("Daily task manager")
        self.tasks = []                     # FIXED
        self.load_tasks()

        self.task_entry = tk.Entry(root, width=40)
        self.task_entry.pack(pady=10)

        tk.Button(root, text="Add Task", command=self.add_task).pack()

        self.task_listbox = tk.Listbox(root, width=50, height=10)
        self.task_listbox.pack(pady=10)

        tk.Button(root, text="Delete Task", command=self.delete_task).pack()
        tk.Button(root, text="Save Tasks", command=self.save_tasks).pack()
        tk.Button(root, text="Exit", command=self.root.quit).pack()

        self.display_tasks()

    # add_task()
    def add_task(self):
        task = self.task_entry.get()
        if task != "":
            self.tasks.append(task)
            self.task_entry.delete(0, tk.END)
            self.display_tasks()
        else:
            messagebox.showwarning("Warning", "Task cannot be empty")

    # delete_task()
    def delete_task(self):
        try:
            selected_index = self.task_listbox.curselection()
            index = selected_index[0]
            del self.tasks[index]
            self.display_tasks()
        except:
            messagebox.showerror("Error", "Please select a task")

    # display_tasks()
    def display_tasks(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            self.task_listbox.insert(tk.END, task)

    # save_tasks()
    def save_tasks(self):
        with open("tasks.dat", "wb") as f:
            pickle.dump(self.tasks, f)

    # load_tasks()
    def load_tasks(self):
        if os.path.exists("tasks.dat"):
            with open("tasks.dat", "rb") as f:
                self.tasks = pickle.load(f)


root = tk.Tk()
app = Taskmanager(root)
root.mainloop()
