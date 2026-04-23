# Author: Kael
# Date: 4/23/2026
# Program Title: MPG Calculator

import tkinter as tk
from tkinter import ttk

def calculate_mpg():
    try:
        gallons = float(gallons_entry.get())
        miles = float(miles_entry.get())
        mpg = miles / gallons
        result_label.config(text=f"MPG: {mpg:.2f}")
    except ValueError:
        result_label.config(text="Please enter valid numbers.")

# Main window
window = tk.Tk()
window.title("MPG Calculator")

# Gallons input
ttk.Label(window, text="Gallons of gas:").grid(row=0, column=0, padx=10, pady=5)
gallons_entry = ttk.Entry(window)
gallons_entry.grid(row=0, column=1, padx=10, pady=5)

# Miles input
ttk.Label(window, text="Miles on full tank:").grid(row=1, column=0, padx=10, pady=5)
miles_entry = ttk.Entry(window)
miles_entry.grid(row=1, column=1, padx=10, pady=5)

# Calculate button
calc_button = ttk.Button(window, text="Calculate MPG", command=calculate_mpg)
calc_button.grid(row=2, column=0, columnspan=2, pady=10)

# Result label
result_label = ttk.Label(window, text="MPG: ")
result_label.grid(row=3, column=0, columnspan=2, pady=10)

window.mainloop()
