import tkinter as tk
from tkinter import ttk, messagebox

# Conversion dictionaries
length_units = {"Meter": 1, "Kilometer": 1000, "Mile": 1609.34, "Foot": 0.3048}
weight_units = {"Gram": 1, "Kilogram": 1000, "Pound": 453.592, "Ounce": 28.3495}

# Temperature conversion
def convert_temperature(value, from_unit, to_unit):
    if from_unit == "Celsius":
        return (value * 9/5) + 32 if to_unit == "Fahrenheit" else value + 273.15 if to_unit == "Kelvin" else value
    elif from_unit == "Fahrenheit":
        return (value - 32) * 5/9 if to_unit == "Celsius" else (value - 32) * 5/9 + 273.15 if to_unit == "Kelvin" else value
    elif from_unit == "Kelvin":
        return value - 273.15 if to_unit == "Celsius" else (value - 273.15) * 9/5 + 32 if to_unit == "Fahrenheit" else value

# Main conversion
def convert_units():
    try:
        value = float(entry_value.get())
        from_unit = combo_from.get()
        to_unit = combo_to.get()
        category = combo_category.get()

        if category == "Length":
            result = value * length_units[from_unit] / length_units[to_unit]
        elif category == "Weight":
            result = value * weight_units[from_unit] / weight_units[to_unit]
        elif category == "Temperature":
            result = convert_temperature(value, from_unit, to_unit)
        else:
            messagebox.showerror("Error", "Invalid category!")
            return

        label_result.config(text=f"Result: {result:.4f}")  # Update text properly
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

# Update units dynamically
def update_units(event=None):
    category = combo_category.get()
    if category == "Length":
        units = list(length_units.keys())
    elif category == "Weight":
        units = list(weight_units.keys())
    elif category == "Temperature":
        units = ["Celsius", "Fahrenheit", "Kelvin"]
    else:
        units = []
    
    combo_from["values"] = units
    combo_to["values"] = units
    if units:
        combo_from.current(0)
        combo_to.current(1)

# ---------------- UI ----------------
root = tk.Tk()
root.title("Unit Converter - Dark Mode")
root.geometry("370x300")
root.resizable(False, False)

# Dark mode colors
bg_color = "#1e1e1e"
fg_color = "#ffffff"
accent_color = "#00adb5"
btn_color = "#393e46"

root.configure(bg=bg_color)

style = ttk.Style()
style.theme_use("clam")

# Styling widgets
style.configure("TLabel", background=bg_color, foreground=fg_color, font=("Segoe UI", 10))
style.configure("TButton", background=btn_color, foreground=fg_color, font=("Segoe UI", 10, "bold"), padding=6)
style.map("TButton", background=[("active", accent_color)])
style.configure("TCombobox", fieldbackground=btn_color, background=btn_color, foreground=fg_color, arrowcolor=fg_color)
style.configure("TEntry", fieldbackground=btn_color, foreground=fg_color)

# Widgets
ttk.Label(root, text="Category:").pack(pady=5)
combo_category = ttk.Combobox(root, values=["Length", "Weight", "Temperature"], state="readonly")
combo_category.pack()
combo_category.bind("<<ComboboxSelected>>", update_units)
combo_category.current(0)

ttk.Label(root, text="From:").pack(pady=5)
combo_from = ttk.Combobox(root, state="readonly")
combo_from.pack()

ttk.Label(root, text="To:").pack(pady=5)
combo_to = ttk.Combobox(root, state="readonly")
combo_to.pack()

ttk.Label(root, text="Value:").pack(pady=5)
entry_value = ttk.Entry(root)
entry_value.pack()

ttk.Button(root, text="Convert", command=convert_units).pack(pady=12)

# FIX: Label with explicit bg color
label_result = tk.Label(root, text="Result: ", font=("Segoe UI", 12, "bold"), fg=fg_color, bg=bg_color)
label_result.pack(pady=5)

# Initialize units
update_units()

root.mainloop()
