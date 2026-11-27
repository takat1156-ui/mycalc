import math
import tkinter as tk
from tkinter import messagebox


def sin(x):
    return math.sin(math.radians(x))


def cos(x):
    return math.cos(math.radians(x))


def tan(x):
    return math.tan(math.radians(x))


def sqrt(x):
    return math.sqrt(x)


def calculate(expr):
    table = str.maketrans(
        "۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩",
        "01234567890123456789"
    )
    e = expr.translate(table)
    e = e.replace("×", "*").replace("÷", "/")
    e = e.replace("−", "-").replace("^", "**").replace(" ", "")
    e = e.replace("√", "sqrt(")
    e += ")" * max(0, e.count("(") - e.count(")"))

    safe = {
        "sin": sin,
        "cos": cos,
        "tan": tan,
        "sqrt": sqrt
    }

    return eval(e, {"builtins": None}, safe)


class ModernCalculator:
    def __init__(self, root_obj):
        self.root = root_obj
        self.root.title("Pro Calc")
        self.root.configure(bg="#1e1e1e")

        self.display_var = tk.StringVar()

        self.entry = tk.Entry(
            self.root,
            textvariable=self.display_var,
            font=("Arial", 28),
            fg="white",
            bg="#252526",
            bd=0,
            justify="right"
        )
        self.entry.pack(fill="x", padx=10, pady=25)

        self.btn_frame = tk.Frame(self.root, bg="#1e1e1e")
        self.btn_frame.pack(expand=True, fill="both", padx=5, pady=5)

        buttons = [
            ["C", "DEL", "(", ")"],
            ["7", "8", "9", "÷"],
            ["4", "5", "6", "×"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
            ["sin", "cos", "tan", "√"]
        ]

        for r, row in enumerate(buttons):
            self.btn_frame.grid_rowconfigure(r, weight=1)

            for c, k in enumerate(row):
                self.btn_frame.grid_columnconfigure(c, weight=1)

                if k in ("C", "DEL"):
                    color = "#ff3b30"
                elif k in ("÷", "×", "-", "+", "=", "sin", "cos", "tan", "√", "(", ")"):
                    color = "#ff9500"
                else:
                    color = "#333333"

                btn = tk.Button(
                    self.btn_frame,
                    text=k,
                    font=("Arial", 14, "bold"),
                    fg="white",
                    bg=color,
                    activebackground=color,
                    activeforeground="white",
                    relief="flat",
                    command=lambda x=k: self.press(x)
                )
                btn.grid(row=r, column=c, sticky="nsew", padx=2, pady=2)

    def press(self, k):
        cur = self.display_var.get()

        if k == "C":
            self.display_var.set("")
        elif k == "DEL":
            self.display_var.set(cur[:-1])
        elif k == "=":
            try:
                result = calculate(cur)

                if isinstance(result, float):
                    result = round(result, 10)
                    if result == int(result):
                        result = int(result)

                self.display_var.set(str(result))
            except Exception:
                self.display_var.set("")
                messagebox.showerror("Error", "Check Input")
        elif k == "√":
            self.display_var.set(cur + "√(")
        elif k in ("sin", "cos", "tan"):
            self.display_var.set(cur + k + "(")
        else:
            self.display_var.set(cur + k)


root_window = tk.Tk()
app_instance = ModernCalculator(root_window)
root_window.mainloop()
