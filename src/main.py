import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

import sys
sys.path.append(r"C:\Users\laf28\OneDrive\Documents\GitHub\002-2-intro-objects-lilyyyy-cmyk\src")
from Student import Student #type: ignore
from Course import Course #type: ignore
from Registrar import Registrar #type: ignore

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
    def __init__(self, first_frame, second_frame, third_frame, fourth_frame, fifth_frame, sixth_frame):
        self.first_frame = first_frame
        self.second_frame = second_frame
        self.third_frame = third_frame
        self.fourth_frame = fourth_frame
        self.fifth_frame = fifth_frame
        self.sixth_frame = sixth_frame

        self.registrar = Registrar()

        tk.Button(first_frame, text="View Students", command=self.view_students).pack(pady=25)
        tk.Button(second_frame, text="View Courses", command=self.view_courses).pack(pady=25)
        tk.Button(third_frame, text="Add Student", command=self.add_student).pack(pady=2)
        tk.Button(fourth_frame, text="Add Course", command=self.add_course).pack(pady=2)
        tk.Button(fifth_frame, text="Enroll Student", command=self.enroll_student).pack(pady=25)
        tk.Button(sixth_frame, text="Drop Student", command=self.drop_course).pack(pady=25)

    def create_popup(self, title, width=300, height=400):
            popup = tk.Toplevel()
            popup.title(title)
            popup.geometry(f"{width}x{height}")
            popup.configure(bg="palegreen3")
            return popup

    def view_students(self):
        popup = self.create_popup("View Students")
        listbox = tk.Listbox(popup)
        listbox.pack(fill="both", expand=True, padx=10, pady=10)

        for student in self.registrar.get_students():
            listbox.insert(tk.END, f"{student.get_name()} (ID: {student.id})")

    def view_courses(self):
        popup = self.create_popup("View Courses")
        listbox = tk.Listbox(popup)
        listbox.pack(fill="both", expand=True, padx=10, pady=10)

        for course in self.registrar.get_courses():
            enrolled = len(course.get_students())
            listbox.insert(tk.END, f"{course.get_title()} ({course.get_code()}) - ({enrolled}/{course.get_capacity()})")

    def add_student(self):
        popup = self.create_popup("Add Student", 300, 250)

        ttk.Label(popup, text="Student ID:").pack(padx=10, pady=5)
        entry2 = tk.Entry(popup)
        entry2.pack(padx=10, pady=5)

        ttk.Label(popup, text="Student Name:").pack(padx=10, pady=5)
        entry3 = tk.Entry(popup)
        entry3.pack(padx=10, pady=5)

        def save_student():
            sid = entry2.get().strip()
            name = entry3.get().strip()
            if sid and name:
                try:
                    self.registrar.create_student(sid, name)
                    messagebox.showinfo(f"Student {name} added")
                    popup.destroy()
                except ValueError as e:
                    messagebox.showerror("Error", str(e))
            else:
                messagebox.showwarning("Warning", "Please fill in all fields")
    
        tk.Button(popup, text="Add", command=save_student).pack(pady=10)

    def add_course(self):
        popup = self.create_popup("Add Course", 300, 250)

        ttk.Label(popup, text="Course Code:").pack(padx=10, pady=5)
        entry4 = tk.Entry(popup)
        entry4.pack(padx=10, pady=5)

        ttk.Label(popup, text="Course Title:").pack(padx=10, pady=5)
        entry5 = tk.Entry(popup)
        entry5.pack(padx=10, pady=5)

        ttk.Label(popup, text="Capacity:").pack(padx=10, pady=5)
        entry6 = tk.Entry(popup)
        entry6.pack(padx=10, pady=5)

        def save_course():
            code = entry4.get().strip()
            title = entry5.get().strip()
            capacity = entry6.get().strip()
            if code and title and capacity:
                try:
                    self.registrar.create_course(code, title, int(capacity))
                    messagebox.showinfo(f"Course {title} added")
                    popup.destroy()
                except ValueError as e:
                    messagebox.showerror("Error", str(e))
            else:
                messagebox.showwarning("Warning", "Please fill in all fields")

        tk.Button(popup, text="Add", command=save_course).pack(pady=10)

    def enroll_student(self):
        popup = self.create_popup("Enroll Student", 300, 350)

        ttk.Label(popup, text="Enter a New Student:").pack(padx=10, pady=15)
        s_listbox = tk.Listbox(popup, height=5, selectmode=tk.SINGLE, exportselection=False)
        s_listbox.pack(padx=10, pady=5)

        students = self.registrar.get_students()
        for student in students:
            s_listbox.insert(tk.END, f"{student.get_name()} ({student.id})")

        ttk.Label(popup, text="Select Course:").pack(padx=10, pady=5)
        c_listbox = tk.Listbox(popup, height=5, selectmode=tk.SINGLE, exportselection=False)
        c_listbox.pack(padx=10, pady=5)

        courses = self.registrar.get_courses()
        for course in courses:
            c_listbox.insert(tk.END, f"{course.get_title()} ({course.get_code()})")
        
        def enroll():
            s_index = s_listbox.curselection()
            c_index = c_listbox.curselection()
            if s_index and c_index:
                student = students[s_index[0]]
                course = courses[c_index[0]]
                try:
                    result = self.registrar.enroll(student.id, course.get_code())
                    if result:
                        messagebox.showinfo(f"{student.get_name()} enrolled in {course.get_title()}")
                        popup.destroy()
                    else:
                        messagebox.showerror("Error", "Enrollment failed")
                except ValueError as e:
                    messagebox.showerror("Error", str(e))
            else:
                messagebox.showwarning("Warning", "Please select a student and a course")

        tk.Button(popup, text="Enroll", command=enroll).pack(pady=10)

    def drop_course(self):
        popup = self.create_popup("Drop Course", 300, 300) 

        ttk.Label(popup, text="Select a Student:").pack(padx=10, pady=5)
        s_listbox = tk.Listbox(popup, height=5, selectmode=tk.SINGLE, exportselection=False)
        s_listbox.pack(padx=10, pady=5)

        students = self.registrar.get_students()
        for student in students:
            s_listbox.insert(tk.END, f"{student.get_name()} ({student.id})")

        ttk.Label(popup, text="Select a Course:").pack(padx=10, pady=5)
        c_listbox = tk.Listbox(popup, height=5, selectmode=tk.SINGLE, exportselection=False)
        c_listbox.pack(padx=10, pady=5)

        courses = self.registrar.get_courses()
        for course in courses:
            c_listbox.insert(tk.END, f"{course.get_title()} ({course.get_code()})")

        def drop():
            s_index = s_listbox.curselection()
            c_index = c_listbox.curselection()
            if s_index and c_index:
                student = students[s_index[0]]
                course = courses[c_index[0]]
                try:
                    result = self.registrar.drop(student.id, course.get_code())
                    if result:
                        messagebox.showinfo(f"{student.get_name} dropped")
                        popup.destroy()
                    else:
                        messagebox.showerror("Error", "Drop failed")
                except ValueError as e:
                    messagebox.showerror("Error", str(e))
            else:
                messagebox.showwarning("Warning", "Please select a student and a course")
        
        tk.Button(popup, text="Drop", command=drop).pack(pady=10)


app = App(first_frame, second_frame, third_frame, fourth_frame, fifth_frame, sixth_frame)

root.mainloop()