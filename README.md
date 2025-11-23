#To-Do List App

This is a simple desktop application built with Python and Tkinter that allows users to manage daily tasks. Tasks can be added, viewed, deleted, and saved for future use.

#Features

    Add new tasks

    Delete selected tasks

    Automatically display all current tasks

    Save tasks to a file

    Load tasks automatically when the application starts

#How It Works

The application stores tasks in a list and displays them using a Tkinter Listbox.
Tasks are saved to a file named tasks.dat using Python's pickle module.
When the program starts, it loads previously saved tasks if the file exists.

#Requirements

    Python 3.x

    Tkinter (included with most Python installations)

#How to Run

    Save the script into a file, for example todo_list_app.py.

    Run the script:

    python todo_list_app.py

#Use the interface to add or remove tasks.

#Click "Save Tasks" to store your current task list.

#File Structure
todo_list_app.py
tasks.dat (created automatically after saving tasks)

Notes

    Tasks are saved only when the "Save Tasks" button is clicked.

    If no task file exists, the application starts with an empty list.

    Ensure the script has permission to read and write files in its directory.
