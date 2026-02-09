import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Campus Simulator")
root.geometry("800x600")

root.configure(bg="palegreen4")

main_screen = ttk.Frame(root)
main_screen.pack(fill=tk.BOTH, side=tk.TOP, expand=True, padx=100, pady=250)

main_title = ttk.Label(main_screen, text="Welcome to The Campus Simulator")
main_title.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)

root.mainloop()