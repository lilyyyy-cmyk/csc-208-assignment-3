import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Campus Simulator")
root.geometry("800x600")
s = ttk.Style()

root.configure(bg="palegreen4")
s.configure("My.TFrame", background="palegreen3")

main_screen = ttk.Frame(root, style="My.TFrame")
main_screen.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=200, pady=250)

main_title = ttk.Label(main_screen, text="Welcome to The Campus Simulator", background="palegreen3")
main_title.pack(fill=tk.BOTH, expand=True, padx=100, pady=0)

root.mainloop()