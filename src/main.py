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

first_frame = ttk.Frame(root, style="My.TFrame", height=5)
first_frame.pack(side="left", fill="both", pady=150, padx=100)

second_frame = ttk.Frame(root, style="My.TFrame", height=1)
second_frame.pack(side="right", fill="both", padx=10, pady=10)

root.mainloop()