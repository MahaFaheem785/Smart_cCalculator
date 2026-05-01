import re
import tkinter as tk
from tkinter import ttk, messagebox

import arithmatic
import bmi
import length
import temperature1 as t

ALLOWED_EXPR = re.compile(r"^[0-9+\-*/.() ]+$")


def safe_eval(expression: str):
    expression = expression.strip()
    if not expression:
        raise ValueError("Enter an expression")
    if not ALLOWED_EXPR.fullmatch(expression):
        raise ValueError("Only numbers and + - * / . ( ) are allowed")
    return eval(expression, {"__builtins__": None}, {})


class CalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Smart Calculator UI")
        self.geometry("540x560")
        self.resizable(False, False)
        self.configure(bg="#121212")

        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        self.style.configure("Header.TLabel", font=("Segoe UI", 20, "bold"), foreground="#ffffff", background="#121212")
        self.style.configure("TFrame", background="#121212")
        self.style.configure("Card.TFrame", background="#1f1f1f", relief="flat")
        self.style.configure("TLabel", font=("Segoe UI", 12), foreground="#f2f2f2", background="#121212")
        self.style.configure("Result.TLabel", font=("Segoe UI", 12, "bold"), foreground="#ffffff", background="#121212")
        self.style.configure("TButton", font=("Segoe UI", 12), padding=10, foreground="#ffffff", background="#333333")
        self.style.configure("Primary.TButton", font=("Segoe UI", 12, "bold"), padding=10, foreground="#ffffff", background="#000000")
        self.style.configure("Accent.TButton", font=("Segoe UI", 12, "bold"), padding=10, foreground="#000000", background="#ffffff")
        self.style.configure("TEntry", font=("Segoe UI", 12), fieldbackground="#1f1f1f", foreground="#ffffff", background="#1f1f1f")
        self.style.configure("TNotebook", background="#121212", borderwidth=0)
        self.style.configure("TNotebook.Tab", background="#202020", foreground="#f2f2f2", padding=[12, 8])
        self.style.map("TNotebook.Tab", background=[("selected", "#000000")])
        self.style.map("TButton",
                         background=[("active", "#444444"), ("pressed", "#000000")],
                         foreground=[("disabled", "#888888")])
        self.style.map("Accent.TButton",
                         background=[("active", "#e6e6e6"), ("pressed", "#cccccc")])

        header = ttk.Label(self, text="Smart Calculator", style="Header.TLabel")
        header.pack(pady=(12, 8))

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(expand=True, fill="both", padx=12, pady=8)

        self.create_arithmetic_tab()
        self.create_bmi_tab()
        self.create_temperature_tab()
        self.create_length_tab()

    def create_arithmetic_tab(self):
        frame = ttk.Frame(self.notebook, style="Card.TFrame")
        self.notebook.add(frame, text="Calculator")

        label = ttk.Label(frame, text="Enter expression or use buttons:")
        label.pack(pady=(12, 4), anchor="w", padx=12)

        self.expr_var = tk.StringVar()
        expr_entry = ttk.Entry(frame, textvariable=self.expr_var, width=28)
        expr_entry.pack(padx=12, pady=(0, 12))
        expr_entry.focus()

        button_frame = ttk.Frame(frame)
        button_frame.pack(padx=12, pady=4)

        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "**", "+"],
        ]

        for row in buttons:
            row_frame = ttk.Frame(button_frame)
            row_frame.pack(fill="x", pady=2)
            for text in row:
                button = ttk.Button(row_frame, text=text, command=lambda value=text: self.append_expression(value))
                button.pack(side="left", expand=True, fill="x", padx=2)

        action_frame = ttk.Frame(frame)
        action_frame.pack(padx=12, pady=(8, 0), fill="x")

        clear_button = ttk.Button(action_frame, text="Clear", command=self.clear_expression, style="Primary.TButton")
        clear_button.pack(side="left", expand=True, fill="x", padx=2)

        result_button = ttk.Button(action_frame, text="Calculate", command=self.calculate_expression, style="Accent.TButton")
        result_button.pack(side="left", expand=True, fill="x", padx=2)

        self.arith_result = ttk.Label(frame, text="Result: ", style="Result.TLabel")
        self.arith_result.pack(padx=12, pady=(12, 8), anchor="w")

    def create_bmi_tab(self):
        frame = ttk.Frame(self.notebook, style="Card.TFrame")
        self.notebook.add(frame, text="BMI")

        ttk.Label(frame, text="Height (feet):").pack(pady=(14, 2), anchor="w", padx=12)
        self.height_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.height_var).pack(padx=12, fill="x")

        ttk.Label(frame, text="Weight (kg):").pack(pady=(12, 2), anchor="w", padx=12)
        self.weight_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.weight_var).pack(padx=12, fill="x")

        ttk.Button(frame, text="Compute BMI", command=self.calculate_bmi, style="Accent.TButton").pack(padx=12, pady=16, fill="x")
        self.bmi_result = ttk.Label(frame, text="BMI: ", style="Result.TLabel")
        self.bmi_result.pack(padx=12, pady=(0, 6), anchor="w")
        self.bmi_category = ttk.Label(frame, text="Category: ", font=("Segoe UI", 12, "bold"))
        self.bmi_category.pack(padx=12, pady=(0, 6), anchor="w")

    def create_temperature_tab(self):
        frame = ttk.Frame(self.notebook, style="Card.TFrame")
        self.notebook.add(frame, text="Temperature")

        ttk.Label(frame, text="Celsius:").pack(pady=(14, 2), anchor="w", padx=12)
        self.celsius_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.celsius_var).pack(padx=12, fill="x")

        ttk.Button(frame, text="Convert to Fahrenheit", command=self.convert_c_to_f, style="Accent.TButton").pack(padx=12, pady=10, fill="x")
        self.temp_f_result = ttk.Label(frame, text="Fahrenheit: ", style="Result.TLabel")
        self.temp_f_result.pack(padx=12, pady=(0, 8), anchor="w")

        ttk.Separator(frame, orient="horizontal").pack(fill="x", padx=12, pady=12)

        ttk.Label(frame, text="Fahrenheit:").pack(pady=(0, 2), anchor="w", padx=12)
        self.fahrenheit_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.fahrenheit_var).pack(padx=12, fill="x")

        ttk.Button(frame, text="Convert to Celsius", command=self.convert_f_to_c, style="Accent.TButton").pack(padx=12, pady=10, fill="x")
        self.temp_c_result = ttk.Label(frame, text="Celsius: ", style="Result.TLabel")
        self.temp_c_result.pack(padx=12, pady=(0, 8), anchor="w")

    def create_length_tab(self):
        frame = ttk.Frame(self.notebook, style="Card.TFrame")
        self.notebook.add(frame, text="Length")

        ttk.Label(frame, text="Meters:").pack(pady=(14, 2), anchor="w", padx=12)
        self.meters_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.meters_var).pack(padx=12, fill="x")
        ttk.Button(frame, text="Convert from Meters", command=self.convert_from_meters, style="Accent.TButton").pack(padx=12, pady=10, fill="x")
        self.km_result = ttk.Label(frame, text="Kilometers: ", style="Result.TLabel")
        self.km_result.pack(padx=12, pady=(0, 4), anchor="w")
        self.feet_result = ttk.Label(frame, text="Feet: ", font=("Segoe UI", 12, "bold"))
        self.feet_result.pack(padx=12, pady=(0, 8), anchor="w")

        ttk.Separator(frame, orient="horizontal").pack(fill="x", padx=12, pady=12)

        ttk.Label(frame, text="Feet:").pack(pady=(0, 2), anchor="w", padx=12)
        self.feet_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.feet_var).pack(padx=12, fill="x")
        ttk.Button(frame, text="Convert from Feet", command=self.convert_from_feet, style="Accent.TButton").pack(padx=12, pady=10, fill="x")
        self.meters_result = ttk.Label(frame, text="Meters: ", style="Result.TLabel")
        self.meters_result.pack(padx=12, pady=(0, 8), anchor="w")

    def append_expression(self, value: str):
        current = self.expr_var.get()
        self.expr_var.set(current + value)

    def clear_expression(self):
        self.expr_var.set("")
        self.arith_result.config(text="Result: ")

    def calculate_expression(self):
        expression = self.expr_var.get()
        try:
            result = safe_eval(expression)
            self.arith_result.config(text=f"Result: {result}")
        except Exception as exc:
            messagebox.showerror("Calculation error", str(exc))

    def calculate_bmi(self):
        try:
            height = float(self.height_var.get())
            weight = float(self.weight_var.get())
            bmi_value = bmi.calculate_bmi(height, weight)
            category = bmi.bmi_category(bmi_value)
            self.bmi_result.config(text=f"BMI: {bmi_value:.2f}")
            self.bmi_category.config(text=f"Category: {category}")
        except Exception as exc:
            messagebox.showerror("BMI error", str(exc))

    def convert_c_to_f(self):
        try:
            c = float(self.celsius_var.get())
            f = t.c_to_f(c)
            self.temp_f_result.config(text=f"Fahrenheit: {f:.2f}")
        except Exception as exc:
            messagebox.showerror("Conversion error", str(exc))

    def convert_f_to_c(self):
        try:
            f = float(self.fahrenheit_var.get())
            c = t.f_to_c(f)
            self.temp_c_result.config(text=f"Celsius: {c:.2f}")
        except Exception as exc:
            messagebox.showerror("Conversion error", str(exc))

    def convert_from_meters(self):
        try:
            meters = float(self.meters_var.get())
            km_value = length.meters_to_km(meters)
            feet_value = length.meters_to_feet(meters)
            self.km_result.config(text=f"Kilometers: {km_value:.4f}")
            self.feet_result.config(text=f"Feet: {feet_value:.4f}")
        except Exception as exc:
            messagebox.showerror("Conversion error", str(exc))

    def convert_from_feet(self):
        try:
            feet = float(self.feet_var.get())
            meters_value = length.feet_to_meters(feet)
            self.meters_result.config(text=f"Meters: {meters_value:.4f}")
        except Exception as exc:
            messagebox.showerror("Conversion error", str(exc))


if __name__ == "__main__":
    app = CalculatorApp()
    app.mainloop()
