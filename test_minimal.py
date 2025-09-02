#!/usr/bin/env python3
print("Starting test...")

print("Importing tkinter...")
import tkinter as tk

print("Importing matplotlib...")
import matplotlib
matplotlib.use('TkAgg')

print("Importing pyplot...")
import matplotlib.pyplot as plt

print("Importing FigureCanvasTkAgg...")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

print("Importing Figure...")
from matplotlib.figure import Figure

print("Importing numpy...")
import numpy as np

print("All imports successful!")

print("Creating tkinter window...")
root = tk.Tk()
root.title("Test")
root.geometry("300x200")

label = tk.Label(root, text="Hello World!")
label.pack()

print("Starting mainloop...")
root.mainloop()