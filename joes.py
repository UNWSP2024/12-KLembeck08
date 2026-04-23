# Author: Kael
# Date: 4/23/2026
# Program Title: Joe's Automotive Service Calculator

import tkinter as tk
from tkinter import ttk

def calculate_total():
    total = 0
    if oil_var.get(): total += 30
    if lube_var.get(): total += 20
    if rad_var.get(): total += 40
    if trans_var.get(): total += 100
    if insp_var.get(): total += 35
    if muff_var.get(): total += 200
    if tire_var.get(): total += 20

    total_label.config(text=f"Total Charges: ${total:.2f}")

# Main window
window = tk.Tk()
window.title("Joe's Automotive")

# Checkbutton variables
oil_var = tk.BooleanVar()
lube_var = tk.BooleanVar()
rad_var = tk.BooleanVar()
trans_var = tk.BooleanVar()
insp_var = tk.BooleanVar()
muff_var = tk.BooleanVar()
tire_var = tk.BooleanVar()

# Checkbuttons
ttk.Checkbutton(window, text="Oil Change ($30)", variable=oil_var).pack(anchor="w")
ttk.Checkbutton(window, text="Lube Job ($20)", variable=lube_var).pack(anchor="w")
ttk.Checkbutton(window, text="Radiator Flush ($40)", variable=rad_var).pack(anchor="w")
ttk.Checkbutton(window, text="Transmission Fluid ($100)", variable=trans_var).pack(anchor="w")
ttk.Checkbutton(window, text="Inspection ($35)", variable=insp_var).pack(anchor="w")
ttk.Checkbutton(window, text="Muffler Replacement ($200)", variable=muff_var).pack(anchor="w")
ttk.Checkbutton(window, text="Tire Rotation ($20)", variable=tire_var).pack(anchor="w")

# Button
ttk.Button(window, text="Calculate Total", command=calculate_total).pack(pady=10)

# Result label
total_label = ttk.Label(window, text="Total Charges: $0.00")
total_label.pack(pady=10)

window.mainloop()
