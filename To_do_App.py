# C:\Users\Hp Envy Pro-4\Documents\0 SQI OCTOBER COHORT\CLASS RESOURCES\8. Python\Assignment

'''
Mr Damilare
python To_do_App.py
3 types of code
'''





# 1
# BASED ON CODE FROM CLASS (CRUD operations-> Create, Read, Update, Delete)

Task_list = []
Completed_Tasks = []  
Uncompleted_Tasks = []  

while True:
    print('''
    1. Add Task
    2. Edit Task
    3. Delete Task
    4. View All Tasks
    5. View Completed Tasks
    6. View Uncompleted Tasks
    #. Exit 
    ''')
    
    option = input('Option: ').strip()
    
    if option == '#':
        break
        
    elif option == '1':
        task = {
            "date": input('Date: ').strip(),
            "priority": input('Priority (High/Medium/Low): ').strip().title(),
            "task": input('Task: ').strip(),
            "complete": input('Task Complete? (Yes/No): ').strip().title()
        }
        Task_list.append(task)
        print('\nTask added successfully')

    elif option == '2':
        if not Task_list:
            print("\nNo tasks available to edit!")
            continue
            
        print("\nTasks:")
        for i, task in enumerate(Task_list, 1):
            print(f"{i}. {task['task']}")
            
        try:
            edit = int(input('\nEdit the Task at number: '))
            if edit < 1 or edit > len(Task_list):
                print("Invalid task number!")
                continue
                
            index = edit - 1
            task = Task_list[index]

            print(f"\n{'='*45}")
            print("Press enter to retain previous value")
            print(f"{'='*45}")

            date = input(f'\nDate ({task["date"]}): ').strip()
            priority = input(f'Priority (High/Medium/Low) ({task["priority"]}): ').strip().title()
            task_text = input(f'Task ({task["task"]}): ').strip()
            complete = input(f'Complete ({task["complete"]}) (Yes/No): ').strip().title()

            edited_task = {
                "date": task['date'] if not date else date,
                "priority": task['priority'] if not priority else priority,
                "task": task['task'] if not task_text else task_text,
                "complete": task['complete'] if not complete else complete
            }

            Task_list[index] = edited_task
            print('\nTask edited successfully')
            
        except ValueError:
            print("Please enter a valid number!")

    elif option == '3':
        if not Task_list:
            print("\nNo tasks available to delete!")
            continue
            
        print("\nTasks:")
        for i, task in enumerate(Task_list, 1):
            print(f"{i}. {task['task']}")
            
        try:
            delete = int(input('\nDelete the Task at number: '))
            if delete < 1 or delete > len(Task_list):
                print("Invalid task number!")
                continue
                
            index = delete - 1
            Task_list.pop(index) 
            print('\nTask deleted successfully')
            
        except ValueError:
            print("Please enter a valid number!")

    elif option == '4':
        if not Task_list:
            print("\nNo tasks available!")
        else:
            print("\nAll Tasks:")
            for i, task in enumerate(Task_list, 1):
                print(f"{i}. Date: {task['date']} | Priority: {task['priority']} | Task: {task['task']} | Complete: {task['complete']}")

    elif option == '5':
        # Get only completed tasks (where complete == "Yes")
        completed_tasks = [task for task in Task_list if task['complete'].lower() == 'yes']
        
        if not completed_tasks:
            print("\nNo completed tasks available!")

        else:
            print("\nCompleted Tasks:")
            for i, task in enumerate(completed_tasks, 1):
                print(f"{i}. Date: {task['date']} | Priority: {task['priority']} | Task: {task['task']}")

    elif option == '6':
        # Get only uncompleted tasks (where complete == "No")
        uncompleted_tasks = [task for task in Task_list if task['complete'].lower() == 'no']
        
        if not uncompleted_tasks:
            print("\nNo uncompleted tasks available!")

        else:
            print("\nUncompleted Tasks:")
            for i, task in enumerate(uncompleted_tasks, 1):
                print(f"{i}. Date: {task['date']} | Priority: {task['priority']} | Task: {task['task']}")

            
    else:
        print("\nInvalid option! Please try again.")


















# 2
# Dumbing down the code

# active_tasks = []    # Tasks not completed
# completed_tasks = []  # Completed tasks

# def display_tasks(tasks, title):
#     """Helper function to display tasks"""
#     if not tasks:
#         print(f"\nNo {title} available!")
#         return
        
#     print(f"\n{title}:")
#     for i, task in enumerate(tasks, 1):
#         status = "✓" if task['complete'] == "Yes" else " "
#         print(f"{i}. Date: {task['date']} | Priority: {task['priority']} | Task: {task['task']} | Complete: [{status}]")

# def edit_task(task_list, list_name):
#     """Helper function to edit tasks in any list"""
#     if not task_list:
#         print(f"\nNo tasks to edit in {list_name}!")
#         return False
        
#     display_tasks(task_list, f"Tasks in {list_name}")
#     try:
#         edit_index = int(input('\nSelect task number to edit: ').strip()) - 1
#         if edit_index < 0 or edit_index >= len(task_list):
#             print("Invalid task number!")
#             return False
            
#         task = task_list[edit_index]
        
#         print(f"\n{'='*45}")
#         print("Press enter to retain previous value")
#         print(f"{'='*45}")
        
#         # Get updated values or keep existing
#         new_date = input(f'Date ({task["date"]}): ').strip()
#         new_priority = input(f'Priority ({task["priority"]}): ').strip()
#         new_task = input(f'Task ({task["task"]}): ').strip()
#         new_complete = input(f'Complete ({task["complete"]}) (Yes/No): ').strip().title()
        
#         # Update task with new values if provided
#         if new_date: task['date'] = new_date
#         if new_priority: task['priority'] = new_priority
#         if new_task: task['task'] = new_task
#         if new_complete: 
#             task['complete'] = new_complete
            
#             # Move between lists if completion status changed
#             if new_complete == "Yes" and task_list is active_tasks:
#                 # Move to completed tasks
#                 completed_tasks.append(task.copy())
#                 active_tasks.pop(edit_index)
#                 print('\nTask marked as complete and moved to completed tasks')
#                 return True
#             elif new_complete == "No" and task_list is completed_tasks:
#                 # Move back to active tasks
#                 active_tasks.append(task.copy())
#                 completed_tasks.pop(edit_index)
#                 print('\nTask marked as incomplete and moved back to active tasks')
#                 return True
        
#         print('\nTask edited successfully')
#         return True
        
#     except ValueError:
#         print("Please enter a valid number!")
#         return False

# def delete_task(task_list, list_name):
#     """Helper function to delete tasks from any list"""
#     if not task_list:
#         print(f"\nNo tasks to delete in {list_name}!")
#         return False
        
#     display_tasks(task_list, f"Tasks in {list_name}")
#     try:
#         delete_index = int(input('\nSelect task number to delete: ').strip()) - 1
#         if delete_index < 0 or delete_index >= len(task_list):
#             print("Invalid task number!")
#             return False
            
#         deleted_task = task_list.pop(delete_index)
#         print(f"Task '{deleted_task['task']}' deleted successfully")
#         return True
        
#     except ValueError:
#         print("Please enter a valid number!")
#         return False

# # Main application loop
# while True:
#     print('''
#     1. Add Task
#     2. View Active Tasks
#     3. Edit Active Tasks
#     4. Delete Active Tasks
#     5. View Completed Tasks
#     6. Edit Completed Tasks
#     7. Delete Completed Tasks
#     #. Exit 
#     ''')
    
#     option = input('Option: ').strip()
    
#     if option == '#':
#         break
        
#     elif option == '1':
#         task = {
#             "date": input('Date: ').strip(),
#             "priority": input('Priority (High/Medium/Low): ').strip(),
#             "task": input('Task: ').strip(),
#             "complete": "No"  # New tasks are incomplete by default
#         }
#         active_tasks.append(task)
#         print('\nTask added successfully')

#     elif option == '2':
#         display_tasks(active_tasks, "Active Tasks")

#     elif option == '3':
#         edit_task(active_tasks, "Active Tasks")

#     elif option == '4':
#         delete_task(active_tasks, "Active Tasks")

#     elif option == '5':
#         display_tasks(completed_tasks, "Completed Tasks")
        
#     elif option == '6':
#         edit_task(completed_tasks, "Completed Tasks")
        
#     elif option == '7':
#         delete_task(completed_tasks, "Completed Tasks")
                
#     else:
#         print("Invalid option! Please choose 1-7 or # to exit")
















# 3
# MORE ADVANCED

# import tkinter as tk
# from tkinter import ttk, messagebox, filedialog
# import json
# import datetime
# import os

# class TodoApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("PyTask - Smart To-Do List")
#         self.root.geometry("800x600")
#         self.root.configure(bg="#f0f8ff")
#         self.root.resizable(True, True)
        
#         # Initialize variables
#         self.tasks = []
#         self.categories = ["Personal", "Work", "Shopping", "Health", "Other"]
#         self.priorities = ["Low", "Medium", "High"]
        
#         # Create GUI elements
#         self.create_widgets()
        
#         # Load tasks from file
#         self.load_tasks()
    
#     def create_widgets(self):
#         # Custom style
#         style = ttk.Style()
#         style.configure("TButton", font=("Arial", 10), padding=5)
#         style.configure("TEntry", font=("Arial", 12), padding=5)
#         style.configure("Treeview", font=("Arial", 10), rowheight=25)
#         style.configure("Treeview.Heading", font=("Arial", 11, "bold"))
        
#         # Header frame
#         header_frame = tk.Frame(self.root, bg="#4a86e8")
#         header_frame.pack(fill="x", padx=10, pady=10)
        
#         title_label = tk.Label(
#             header_frame, 
#             text="PyTask - Your Smart To-Do List",
#             font=("Arial", 20, "bold"),
#             fg="white",
#             bg="#4a86e8"
#         )
#         title_label.pack(pady=15)
        
#         # Input frame
#         input_frame = tk.Frame(self.root, bg="#f0f8ff")
#         input_frame.pack(fill="x", padx=20, pady=10)
        
#         # Task input
#         tk.Label(
#             input_frame, 
#             text="Task:", 
#             font=("Arial", 12), 
#             bg="#f0f8ff"
#         ).grid(row=0, column=0, padx=5, pady=5, sticky="w")
        
#         self.task_entry = ttk.Entry(input_frame, width=40)
#         self.task_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
#         self.task_entry.focus()
        
#         # Due date
#         tk.Label(
#             input_frame, 
#             text="Due Date:", 
#             font=("Arial", 12), 
#             bg="#f0f8ff"
#         ).grid(row=0, column=2, padx=5, pady=5, sticky="w")
        
#         self.due_date_entry = ttk.Entry(input_frame, width=12)
#         self.due_date_entry.grid(row=0, column=3, padx=5, pady=5)
#         self.due_date_entry.insert(0, datetime.date.today().strftime("%Y-%m-%d"))
        
#         # Category
#         tk.Label(
#             input_frame, 
#             text="Category:", 
#             font=("Arial", 12), 
#             bg="#f0f8ff"
#         ).grid(row=1, column=0, padx=5, pady=5, sticky="w")
        
#         self.category_var = tk.StringVar()
#         self.category_combobox = ttk.Combobox(
#             input_frame, 
#             textvariable=self.category_var, 
#             values=self.categories, 
#             width=15
#         )
#         self.category_combobox.grid(row=1, column=1, padx=5, pady=5, sticky="w")
#         self.category_combobox.set("Personal")
        
#         # Priority
#         tk.Label(
#             input_frame, 
#             text="Priority:", 
#             font=("Arial", 12), 
#             bg="#f0f8ff"
#         ).grid(row=1, column=2, padx=5, pady=5, sticky="w")
        
#         self.priority_var = tk.StringVar()
#         self.priority_combobox = ttk.Combobox(
#             input_frame, 
#             textvariable=self.priority_var, 
#             values=self.priorities, 
#             width=10
#         )
#         self.priority_combobox.grid(row=1, column=3, padx=5, pady=5, sticky="w")
#         self.priority_combobox.set("Medium")
        
#         # Add task button
#         add_button = ttk.Button(
#             input_frame, 
#             text="Add Task", 
#             command=self.add_task,
#             style="TButton"
#         )
#         add_button.grid(row=1, column=4, padx=10, pady=5)
        
#         # Task list frame
#         list_frame = tk.Frame(self.root, bg="#f0f8ff")
#         list_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
#         # Treeview for tasks
#         self.task_tree = ttk.Treeview(
#             list_frame, 
#             columns=("ID", "Task", "Due Date", "Category", "Priority", "Completed"),
#             show="headings",
#             selectmode="browse"
#         )
        
#         # Configure columns
#         self.task_tree.column("ID", width=40, anchor="center")
#         self.task_tree.column("Task", width=250, anchor="w")
#         self.task_tree.column("Due Date", width=100, anchor="center")
#         self.task_tree.column("Category", width=100, anchor="center")
#         self.task_tree.column("Priority", width=80, anchor="center")
#         self.task_tree.column("Completed", width=80, anchor="center")
        
#         # Configure headings
#         self.task_tree.heading("ID", text="ID")
#         self.task_tree.heading("Task", text="Task")
#         self.task_tree.heading("Due Date", text="Due Date")
#         self.task_tree.heading("Category", text="Category")
#         self.task_tree.heading("Priority", text="Priority")
#         self.task_tree.heading("Completed", text="Completed")
        
#         # Add scrollbar
#         scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.task_tree.yview)
#         self.task_tree.configure(yscrollcommand=scrollbar.set)
        
#         # Grid layout
#         self.task_tree.grid(row=0, column=0, sticky="nsew")
#         scrollbar.grid(row=0, column=1, sticky="ns")
        
#         # Configure grid weights
#         list_frame.grid_columnconfigure(0, weight=1)
#         list_frame.grid_rowconfigure(0, weight=1)
        
#         # Action buttons frame
#         button_frame = tk.Frame(self.root, bg="#f0f8ff")
#         button_frame.pack(fill="x", padx=20, pady=10)
        
#         # Action buttons
#         complete_button = ttk.Button(
#             button_frame, 
#             text="Mark Complete", 
#             command=self.toggle_complete,
#             width=15
#         )
#         complete_button.pack(side="left", padx=5)
        
#         edit_button = ttk.Button(
#             button_frame, 
#             text="Edit Task", 
#             command=self.edit_task,
#             width=15
#         )
#         edit_button.pack(side="left", padx=5)
        
#         delete_button = ttk.Button(
#             button_frame, 
#             text="Delete Task", 
#             command=self.delete_task,
#             width=15
#         )
#         delete_button.pack(side="left", padx=5)
        
#         clear_button = ttk.Button(
#             button_frame, 
#             text="Clear All", 
#             command=self.clear_tasks,
#             width=15
#         )
#         clear_button.pack(side="left", padx=5)
        
#         save_button = ttk.Button(
#             button_frame, 
#             text="Save Tasks", 
#             command=self.save_tasks,
#             width=15
#         )
#         save_button.pack(side="right", padx=5)
        
#         load_button = ttk.Button(
#             button_frame, 
#             text="Load Tasks", 
#             command=self.load_tasks_from_file,
#             width=15
#         )
#         load_button.pack(side="right", padx=5)
        
#         # Status bar
#         self.status_var = tk.StringVar()
#         self.status_var.set("Ready | Tasks: 0")
#         status_bar = tk.Label(
#             self.root, 
#             textvariable=self.status_var,
#             bd=1, 
#             relief="sunken", 
#             anchor="w",
#             bg="#e0e0e0",
#             font=("Arial", 10)
#         )
#         status_bar.pack(side="bottom", fill="x")
        
#         # Bind double click to edit
#         self.task_tree.bind("<Double-1>", self.on_double_click)
        
#     def add_task(self):
#         task = self.task_entry.get().strip()
#         due_date = self.due_date_entry.get().strip()
#         category = self.category_var.get()
#         priority = self.priority_var.get()
        
#         if not task:
#             messagebox.showwarning("Input Error", "Task description cannot be empty!")
#             return
            
#         try:
#             # Validate date format
#             datetime.datetime.strptime(due_date, "%Y-%m-%d")
#         except ValueError:
#             messagebox.showwarning("Date Error", "Invalid date format! Use YYYY-MM-DD")
#             return
            
#         task_id = len(self.tasks) + 1
#         new_task = {
#             "id": task_id,
#             "task": task,
#             "due_date": due_date,
#             "category": category,
#             "priority": priority,
#             "completed": False
#         }
        
#         self.tasks.append(new_task)
#         self.update_task_list()
        
#         # Clear input fields
#         self.task_entry.delete(0, tk.END)
#         self.due_date_entry.delete(0, tk.END)
#         self.due_date_entry.insert(0, datetime.date.today().strftime("%Y-%m-%d"))
        
#         self.status_var.set(f"Task added successfully! | Total tasks: {len(self.tasks)}")
        
#     def update_task_list(self):
#         # Clear current treeview
#         for item in self.task_tree.get_children():
#             self.task_tree.delete(item)
            
#         # Add tasks to treeview
#         for task in self.tasks:
#             completed = "Yes" if task["completed"] else "No"
            
#             # Color coding based on priority and completion
#             tags = ()
#             if task["completed"]:
#                 tags = ("completed",)
#             elif task["priority"] == "High":
#                 tags = ("high",)
#             elif task["priority"] == "Medium":
#                 tags = ("medium",)
#             else:
#                 tags = ("low",)
                
#             self.task_tree.insert(
#                 "", "end", 
#                 values=(
#                     task["id"],
#                     task["task"],
#                     task["due_date"],
#                     task["category"],
#                     task["priority"],
#                     completed
#                 ),
#                 tags=tags
#             )
            
#         # Configure tag colors
#         self.task_tree.tag_configure("completed", foreground="gray")
#         self.task_tree.tag_configure("high", foreground="red")
#         self.task_tree.tag_configure("medium", foreground="orange")
#         self.task_tree.tag_configure("low", foreground="green")
        
#         # Update status
#         completed_count = sum(1 for task in self.tasks if task["completed"])
#         self.status_var.set(f"Tasks: {len(self.tasks)} | Completed: {completed_count} | Pending: {len(self.tasks) - completed_count}")
        
#     def toggle_complete(self):
#         selected = self.task_tree.selection()
#         if not selected:
#             messagebox.showwarning("Selection Error", "Please select a task first!")
#             return
            
#         item = self.task_tree.item(selected[0])
#         task_id = item["values"][0]
        
#         for task in self.tasks:
#             if task["id"] == task_id:
#                 task["completed"] = not task["completed"]
#                 break
                
#         self.update_task_list()
#         self.status_var.set(f"Task status updated! | ID: {task_id}")
        
#     def edit_task(self):
#         selected = self.task_tree.selection()
#         if not selected:
#             messagebox.showwarning("Selection Error", "Please select a task first!")
#             return
            
#         item = self.task_tree.item(selected[0])
#         task_id = item["values"][0]
        
#         # Find the task
#         task_to_edit = None
#         for task in self.tasks:
#             if task["id"] == task_id:
#                 task_to_edit = task
#                 break
                
#         if task_to_edit:
#             # Create edit dialog
#             edit_dialog = tk.Toplevel(self.root)
#             edit_dialog.title("Edit Task")
#             edit_dialog.geometry("400x300")
#             edit_dialog.transient(self.root)
#             edit_dialog.grab_set()
            
#             # Task input
#             tk.Label(edit_dialog, text="Task:", font=("Arial", 12)).pack(padx=10, pady=5, anchor="w")
#             task_entry = ttk.Entry(edit_dialog, width=40)
#             task_entry.pack(padx=10, pady=5, fill="x")
#             task_entry.insert(0, task_to_edit["task"])
            
#             # Due date
#             tk.Label(edit_dialog, text="Due Date:", font=("Arial", 12)).pack(padx=10, pady=5, anchor="w")
#             due_date_entry = ttk.Entry(edit_dialog, width=40)
#             due_date_entry.pack(padx=10, pady=5, fill="x")
#             due_date_entry.insert(0, task_to_edit["due_date"])
            
#             # Category
#             tk.Label(edit_dialog, text="Category:", font=("Arial", 12)).pack(padx=10, pady=5, anchor="w")
#             category_var = tk.StringVar(value=task_to_edit["category"])
#             category_combobox = ttk.Combobox(
#                 edit_dialog, 
#                 textvariable=category_var, 
#                 values=self.categories, 
#                 width=15
#             )
#             category_combobox.pack(padx=10, pady=5, fill="x")
            
#             # Priority
#             tk.Label(edit_dialog, text="Priority:", font=("Arial", 12)).pack(padx=10, pady=5, anchor="w")
#             priority_var = tk.StringVar(value=task_to_edit["priority"])
#             priority_combobox = ttk.Combobox(
#                 edit_dialog, 
#                 textvariable=priority_var, 
#                 values=self.priorities, 
#                 width=15
#             )
#             priority_combobox.pack(padx=10, pady=5, fill="x")
            
#             # Save button
#             def save_edit():
#                 new_task = task_entry.get().strip()
#                 new_due_date = due_date_entry.get().strip()
#                 new_category = category_var.get()
#                 new_priority = priority_var.get()
                
#                 if not new_task:
#                     messagebox.showwarning("Input Error", "Task description cannot be empty!")
#                     return
                    
#                 try:
#                     datetime.datetime.strptime(new_due_date, "%Y-%m-%d")
#                 except ValueError:
#                     messagebox.showwarning("Date Error", "Invalid date format! Use YYYY-MM-DD")
#                     return
                    
#                 task_to_edit["task"] = new_task
#                 task_to_edit["due_date"] = new_due_date
#                 task_to_edit["category"] = new_category
#                 task_to_edit["priority"] = new_priority
                
#                 self.update_task_list()
#                 edit_dialog.destroy()
#                 self.status_var.set(f"Task updated! | ID: {task_id}")
                
#             save_button = ttk.Button(edit_dialog, text="Save Changes", command=save_edit)
#             save_button.pack(pady=10)
            
#     def delete_task(self):
#         selected = self.task_tree.selection()
#         if not selected:
#             messagebox.showwarning("Selection Error", "Please select a task first!")
#             return
            
#         item = self.task_tree.item(selected[0])
#         task_id = item["values"][0]
        
#         if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this task?"):
#             self.tasks = [task for task in self.tasks if task["id"] != task_id]
#             self.update_task_list()
#             self.status_var.set(f"Task deleted! | ID: {task_id}")
            
#     def clear_tasks(self):
#         if not self.tasks:
#             return
            
#         if messagebox.askyesno("Confirm Clear", "Are you sure you want to delete ALL tasks?"):
#             self.tasks = []
#             self.update_task_list()
#             self.status_var.set("All tasks cleared!")
            
#     def save_tasks(self):
#         if not self.tasks:
#             messagebox.showinfo("Save Tasks", "No tasks to save!")
#             return
            
#         file_path = filedialog.asksaveasfilename(
#             defaultextension=".json",
#             filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
#             title="Save Tasks"
#         )
        
#         if not file_path:
#             return
            
#         try:
#             with open(file_path, "w") as f:
#                 json.dump(self.tasks, f, indent=2)
#             self.status_var.set(f"Tasks saved successfully! | File: {os.path.basename(file_path)}")
#         except Exception as e:
#             messagebox.showerror("Save Error", f"Failed to save tasks:\n{str(e)}")
            
#     def load_tasks(self):
#         # Load from default location if exists
#         default_path = "tasks.json"
#         if os.path.exists(default_path):
#             try:
#                 with open(default_path, "r") as f:
#                     self.tasks = json.load(f)
#                 self.update_task_list()
#                 self.status_var.set(f"Tasks loaded from default file | Total tasks: {len(self.tasks)}")
#             except:
#                 pass
                
#     def load_tasks_from_file(self):
#         file_path = filedialog.askopenfilename(
#             filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
#             title="Load Tasks"
#         )
        
#         if not file_path:
#             return
            
#         try:
#             with open(file_path, "r") as f:
#                 self.tasks = json.load(f)
#             self.update_task_list()
#             self.status_var.set(f"Tasks loaded successfully! | File: {os.path.basename(file_path)} | Tasks: {len(self.tasks)}")
#         except Exception as e:
#             messagebox.showerror("Load Error", f"Failed to load tasks:\n{str(e)}")
            
#     def on_double_click(self, event):
#         self.edit_task()

# if __name__ == "__main__":
#     root = tk.Tk()
#     app = TodoApp(root)
#     root.mainloop()


