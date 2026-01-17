import tkinter as tk
from tkinter import ttk
from tkinter import simpledialog

root = tk.Tk()
root.title('ToDo App')
root.geometry('400x600')
root.resizable(False, False)

# Set beautiful color scheme - Light Gray and Bright Blue
BG_COLOR = '#f5f5f5'  # Light Gray
ACCENT_COLOR = '#2196F3'  # Bright Blue
TEXT_COLOR = '#333333'  # Dark Gray
root.config(bg=BG_COLOR)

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
        task_list.append(task)

# when we need to delete we can delete task using delete button.thir is the function it delete
def delete_task():
    try:
        task = listbox.get(tk.ANCHOR)  # tk.ANCHOR is the selected task
        listbox.delete(tk.ANCHOR)
        task_list.remove(task)
        with open('tasklist.txt','w') as file:
            for task in task_list:
                file.write(f'{task}\n')
    except tk.TclError:
        pass

# edit task method for editing existing tasks
def edit_task(event):
    try:
        selected_index = listbox.curselection()[0]
        old_task = listbox.get(selected_index)
        
        # Create a custom dialog window for editing
        edit_window = tk.Toplevel(root)
        edit_window.title("Edit Task")
        edit_window.geometry('500x200')
        edit_window.resizable(False, False)
        edit_window.config(bg=BG_COLOR)
        
        # Center the dialog on the display
        edit_window.update_idletasks()
        width = edit_window.winfo_width()
        height = edit_window.winfo_height()
        x = (edit_window.winfo_screenwidth() // 2) - (width // 2)
        y = (edit_window.winfo_screenheight() // 2) - (height // 2)
        edit_window.geometry(f'{width}x{height}+{x}+{y}')
        
        # Center the dialog on the main window
        edit_window.transient(root)
        edit_window.grab_set()
        
        # Label
        label = tk.Label(edit_window, text="Edit your task:", font=('arial', 12, 'bold'), 
                        bg=BG_COLOR, fg=TEXT_COLOR)
        label.pack(pady=15)
        
        # Text entry
        text_entry = tk.Entry(edit_window, font=('arial', 12), width=50, bg='#ffffff', fg=TEXT_COLOR)
        text_entry.insert(0, old_task.strip())
        text_entry.pack(pady=10, padx=10)
        text_entry.focus()
        text_entry.select_range(0, tk.END)
        button_frame = tk.Frame(edit_window, bg=BG_COLOR)
        button_frame.pack(pady=15)
        
        def save_task():
            new_task = text_entry.get()
            if new_task:
                listbox.delete(selected_index)
                listbox.insert(selected_index, new_task)
                task_list[selected_index] = new_task
                
                # Update the file
                with open('tasklist.txt','w') as file:
                    for task in task_list:
                        file.write(f'{task}\n')
            edit_window.destroy()
        
        # Bind Enter key to save
        text_entry.bind('<Return>', lambda e: save_task())
        
        # Save button
        save_button = tk.Button(button_frame, text='Save', command=save_task,
                               bg=ACCENT_COLOR, fg='#fff', font=('arial', 10, 'bold'),
                               activebackground='#1976D2', activeforeground='#fff',
                               padx=20, pady=8, cursor='hand2')
        save_button.pack(side='left', padx=10)
        
        # Cancel button
        cancel_button = tk.Button(button_frame, text='Cancel', command=edit_window.destroy,
                                 bg='#757575', fg='#fff', font=('arial', 10, 'bold'),
                                 activebackground='#616161', activeforeground='#fff',
                                 padx=20, pady=8, cursor='hand2')
        cancel_button.pack(side='left', padx=10)
        
    except IndexError:
        pass

# We stored the data in the txt file,then we close window and again get task are not their,we can restore the task to the list.this is the it's function
def open_task():
    try:
        with open('tasklist.txt', 'r') as file:
            tasks = file.readlines()
            print(tasks)
        for task in tasks:
            if task != '\n':
                listbox.insert(tk.END,task)
                task_list.append(task)
    except FileNotFoundError:
        pass

# Configure styles for themed elements
style = ttk.Style()
style.theme_use('clam')
style.configure('TFrame', background=BG_COLOR)
style.configure('TLabel', background=BG_COLOR, foreground=TEXT_COLOR, font=('arial', 20, 'bold'))
style.configure('TEntry', fieldbackground='#fff', background=BG_COLOR, foreground=TEXT_COLOR)
style.configure('TButton', background=ACCENT_COLOR, foreground='#fff', font=('arial', 10, 'bold'), borderwidth=0, focuscolor='none')
style.map('TButton', background=[('active', '#1976D2')])

# create the main label
heading = ttk.Label(root, text = "ALL TASKS", font = 'arial 20 bold')
heading.pack(pady=15)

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
listbox = tk.Listbox(frame2, font = 'arial 13' ,width = 40, height = 12, 
                     bg='#ffffff', fg=TEXT_COLOR, selectmode=tk.SINGLE,
                     selectbackground=ACCENT_COLOR, selectforeground='#ffffff', 
                     highlightbackground=ACCENT_COLOR, highlightthickness=2, highlightcolor=ACCENT_COLOR)
listbox.pack(pady=10)

# bind double-click event to edit task
listbox.bind('<Double-Button-1>', edit_task)

# bind Delete key to delete task
listbox.bind('<Delete>', lambda e: delete_task())

open_task()

# create frame for buttons
button_frame = ttk.Frame(root, height=50)
button_frame.pack(side='bottom', pady=10)

# create delete button delete the exersice
delete_button = tk.Button(button_frame, text='DELETE', command=delete_task, 
                         bg=ACCENT_COLOR, fg='#fff', font=('arial', 11, 'bold'),
                         activebackground='#1976D2', activeforeground='#fff',
                         relief=tk.RAISED, bd=2, cursor='hand2')
delete_button.pack(ipady=12, ipadx=25)

# Center the window on the display
root.update_idletasks()
width = root.winfo_width()
height = root.winfo_height()
x = (root.winfo_screenwidth() // 2) - (width // 2)
y = (root.winfo_screenheight() // 2) - (height // 2)
root.geometry(f'{width}x{height}+{x}+{y}')

root.mainloop()