import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Campus Simulator")
root.geometry("800x600")
s = ttk.Style()

root.configure(bg="palegreen4")
s.configure("My.TFrame", background="palegreen3")

main_screen = ttk.Frame(root, style="My.TFrame")
# Place the frame at the top of the root window and span horizontally
main_screen.pack(side="top", fill="x")

main_title = ttk.Label(main_screen, 
                       text="Welcome to The Campus Simulator", 
                       background="palegreen3", 
                       font=("Impact", 16, "underline"))
# Keep the title inside the top frame; give a little vertical padding
main_title.pack(side="top", fill="x", pady=10, padx=250)

first_frame = ttk.Frame(root, style="My.TFrame", width=150)
first_frame.pack(side="left", fill="both", pady=200, padx=25)
first_frame.pack_propagate(False)

first_title = ttk.Label(first_frame,
                        text="View all Students",
                        background="lightpink2",
                        font=("Impact", 14))
first_title.pack(pady=7)

first_button = tk.Button(first_frame, text="View Students")
first_button.pack(pady=25)

second_frame = ttk.Frame(root, style="My.TFrame", width=150)
second_frame.pack(side="left", fill="both", pady=200, padx=25)
second_frame.pack_propagate(False)

second_title = ttk.Label(second_frame,
                        text="View all Courses",
                        background="lightpink2",
                        font=("Impact", 14))
second_title.pack(pady=7)

second_button = tk.Button(second_frame, text="View Courses")
second_button.pack(pady=25)

third_frame = ttk.Frame(root, style="My.TFrame", width=150)
third_frame.pack(side="right", fill="both", pady=200, padx=25)
third_frame.pack_propagate(False)

third_title = ttk.Label(third_frame,
                        text="Add a New \nStudent",
                        background="lightpink2",
                        font=("Impact", 14))
third_title.pack(pady=7)

third_button = tk.Button(third_frame, text="Add Student")
third_button.pack(pady=2)

fourth_frame = ttk.Frame(root, style="My.TFrame", width=150)
fourth_frame.pack(side="right", fill="both", pady=200, padx=25)
fourth_frame.pack_propagate(False)

fourth_title = ttk.Label(fourth_frame,
                        text="Add a New \nCourse",
                        background="lightpink2",
                        font=("Impact", 14))
fourth_title.pack(pady=7)

fourth_button = tk.Button(fourth_frame, text="Add Course")
fourth_button.pack(pady=2)

root.mainloop()

# ---------------------------------------

#class Buttons:
 #   def __init__(self, ):
  #      self.

#def view_students():