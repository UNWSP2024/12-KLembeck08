# Author: Kael
# Date: 4/23/2026
# Program Title: Long-Distance Call Charge Calculator

import tkinter as tk
from tkinter import ttk, messagebox

def calculate_charge():
    try:
        minutes = float(minutes_entry.get())
        rate = rate_var.get()

        if rate == "day":
            cost = minutes * 0.02
        elif rate == "evening":
            cost = minutes * 0.12
        else:
            cost = minutes * 0.05

        messagebox.showinfo("Call Charge", f"Total Charge: ${cost:.2f}")

    except ValueError:
        messagebox.showinfo("Error", "Please enter a valid number of minutes.")

# Main window
window = tk.Tk()
window.title("Long-Distance Call Calculator")

# Rate selection
rate_var = tk.StringVar(value="day")

ttk.Label(window, text="Select Rate Category:").pack(anchor="w")

ttk.Radiobutton(window, text="Daytime (6 AM - 5:59 PM)  $0.02/min",
                variable=rate_var, value="day").pack(anchor="w")

ttk.Radiobutton(window, text="Evening (6 PM - 11:59 PM)  $0.12/min",
                variable=rate_var, value="evening").pack(anchor="w")

ttk.Radiobutton(window, text="Off-Peak (Midnight - 5:59 AM)  $0.05/min",
                variable=rate_var, value="off").pack(anchor="w")

# Minutes entry
ttk.Label(window, text="Enter minutes:").pack(anchor="w", pady=5)
minutes_entry = ttk.Entry(window)
minutes_entry.pack(anchor="w", pady=5)

# Button
ttk.Button(window, text="Calculate Charge", command=calculate_charge).pack(pady=10)

window.mainloop()
