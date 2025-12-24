import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title('ToDo App')
root.geometry('400x500')
root.resizable(False, False)

# we can create the list for the add task
task_list = []

# add task method for the adding task 
def add_task(event):
    task = task_entry.get()
    task_entry.delete(0, tk.END)
    if task:
        with open('tasklist.txt', 'a') as file:
            file.write(f'{task}\n')
        listbox.insert(tk.END, task)
        task_list.append

# when we need to delete we can delete task using delete button.thir is the function it delete
def delete_task():
    task = listbox.get(tk.ANCHOR)  # tk.ANCHOR is the selected task
    listbox.delete(tk.ANCHOR)
    task_list.remove(task)
    with open('tasklist.txt','w') as file:
        for task in task_list:
            file.write(f'{task}\n')

# We stored the data in the txt file,then we close window and again get task are not their,we can restore the task to the list.this is the it's function
def open_task():
    with open('tasklist.txt', 'r') as file:
        tasks = file.readlines()
        print(tasks)
    for task in tasks:
        if task != '\n':
            listbox.insert(tk.END,task)
            task_list.append(task)

# create the main label
heading = ttk.Label(root, text = "ALL TASKS", font = 'arial 20 bold')
heading.pack()

# create entry field frame
frame1 = ttk.Frame(root,width =400,height = 50)
frame1.pack(pady = 20)

# create entry field for frame1
task_entry = ttk.Entry(frame1, font = 'arial 14', width = 32)
task_entry.pack()


task_entry.bind('<Return>', add_task)

# create frame for the display the task list
frame2 = ttk.Frame(root, width = 300, height = 250)
frame2.pack()

# create the list box for the display 
listbox = tk.Listbox(frame2, font = 'arial 13' ,width = 40, height = 16)
listbox.pack()

open_task()

# we can give the stylr for the delete button
s = ttk.Style()
s.configure('TButton' ,font = ('arial ',10,'bold'))

# create delete button delete the exersice
delete_button = ttk.Button(root, text = 'DELETE', command = delete_task)
delete_button.pack(pady = 12, side = 'bottom', ipady = 15, ipadx = 10)

root.mainloop()