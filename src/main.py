import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Campus Simulator")
root.geometry("800x600")
s = ttk.Style()
t = ttk.Style()

root.configure(bg="palegreen4")
s.configure("My.TFrame", background="palegreen3")
t.configure("Cool.TFrame", background="palegreen4")

main_screen = ttk.Frame(root, style="My.TFrame")
# Place the frame at the top of the root window and span horizontally
main_screen.pack(side="top", fill="x")

main_title = ttk.Label(main_screen, 
                       text="Welcome to The Campus Simulator", 
                       background="palegreen3", 
                       font=("Impact", 16, "underline"))
# Keep the title inside the top frame; give a little vertical padding
main_title.pack(side="top", fill="x", pady=10, padx=250)

bottom_container = ttk.Frame(root, style="Cool.TFrame")
bottom_container.pack(side="bottom", pady=50)

fifth_frame = ttk.Frame(bottom_container, style="My.TFrame", width=150, height=150)
fifth_frame.pack(side="left", pady=10, padx=25)
fifth_frame.pack_propagate(False)

fifth_title = ttk.Label(fifth_frame,
                        text="Enroll a Student",
                        background="lightpink2",
                        font=("Impact", 14))
fifth_title.pack(pady=7)

sixth_frame = ttk.Frame(bottom_container, style="My.TFrame", width=150, height=150)
sixth_frame.pack(side="right", pady=10, padx=25)
sixth_frame.pack_propagate(False)

sixth_title = ttk.Label(sixth_frame,
                        text="Drop a Course",
                        background="lightpink2",
                        font=("Impact", 14))
sixth_title.pack(pady=7)

first_frame = ttk.Frame(root, style="My.TFrame", width=150, height=150)
first_frame.pack(side="left", pady=10, padx=25)
first_frame.pack_propagate(False)

first_title = ttk.Label(first_frame,
                        text="View all Students",
                        background="lightpink2",
                        font=("Impact", 14))
first_title.pack(pady=7)

second_frame = ttk.Frame(root, style="My.TFrame", width=150, height=150)
second_frame.pack(side="left", pady=10, padx=25)
second_frame.pack_propagate(False)

second_title = ttk.Label(second_frame,
                        text="View all Courses",
                        background="lightpink2",
                        font=("Impact", 14))
second_title.pack(pady=7)

third_frame = ttk.Frame(root, style="My.TFrame", width=150, height=150)
third_frame.pack(side="right", pady=10, padx=25)
third_frame.pack_propagate(False)

third_title = ttk.Label(third_frame,
                        text="Add a New \nStudent",
                        background="lightpink2",
                        font=("Impact", 14))
third_title.pack(pady=7)

fourth_frame = ttk.Frame(root, style="My.TFrame", width=150, height=150)
fourth_frame.pack(side="right", pady=10, padx=25)
fourth_frame.pack_propagate(False)

fourth_title = ttk.Label(fourth_frame,
                        text="Add a New \nCourse",
                        background="lightpink2",
                        font=("Impact", 14))
fourth_title.pack(pady=7)

# ---------------------------------------

class App:
    def __init__(self, 
                 first_frame, 
                 second_frame, 
                 third_frame, 
                 fourth_frame, 
                 fifth_frame, 
                 sixth_frame):
        self.first_frame = first_frame
        self.second_frame = second_frame
        self.third_frame = third_frame
        self.fourth_frame = fourth_frame
        self.fifth_frame = fifth_frame
        self.sixth_frame = sixth_frame

        tk.Button(first_frame, text="View Students", command=self.view_students).pack(pady=25)
        tk.Button(second_frame, text="View Courses", command=self.view_courses).pack(pady=25)
        tk.Button(third_frame, text="Add Student", command=self.add_student).pack(pady=2)
        tk.Button(fourth_frame, text="Add Course", command=self.add_course).pack(pady=2)
        tk.Button(fifth_frame, text="Enroll Student", command=self.enroll_student).pack(pady=25)
        tk.Button(sixth_frame, text="Drop Student", command=self.drop_student).pack(pady=25)

    def view_students(self):
        popup = tk.Toplevel(self.first_frame)
        popup.title("View Students")
        popup.geometry("200x300")
        popup.configure(bg="palegreen3")
        
        self.listbox = tk.Listbox(popup)
        self.listbox.pack(fill="both", expand=True, padx=10, pady=10)

    def view_courses(self):
        popup = tk.Toplevel(self.second_frame)
        popup.title("View Courses")
        popup.geometry("200x300")
        popup.configure(bg="palegreen3")

        self.listbox = tk.Listbox(popup)
        self.listbox.pack(fill="both", expand=True, padx=10, pady=10)

    def add_student(self):
        popup = tk.Toplevel(self.third_frame)
        popup.title("Add Student")
        popup.geometry("400x300")
        popup.configure(bg="palegreen3")

    def add_course(self):
        popup = tk.Toplevel(self.fourth_frame)
        popup.title("Add Course")
        popup.geometry("400x300")
        popup.configure(bg="palegreen3")

    def enroll_student(self):
        popup = 

    def drop_student(self):
        popup = 


app = App(first_frame, second_frame, third_frame, fourth_frame, fifth_frame, sixth_frame)

root.mainloop()