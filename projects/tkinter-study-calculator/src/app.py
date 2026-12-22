import math
import tkinter as tk
from tkinter import messagebox

def mean_from_text(text: str) -> float:
    try: values = [float(part.strip()) for part in text.split(",") if part.strip()]
    except ValueError as error: raise ValueError("enter comma-separated numbers") from error
    if not values or not all(math.isfinite(value) for value in values):
        raise ValueError("enter at least one finite number")
    return sum(values) / len(values)

def main() -> None:
    root = tk.Tk(); root.title("Study Calculator")
    tk.Label(root, text="Numbers, separated by commas").pack(padx=12, pady=6)
    entry = tk.Entry(root, width=36); entry.pack(padx=12, pady=6)
    result = tk.Label(root, text="Mean: —"); result.pack(padx=12, pady=6)
    def calculate() -> None:
        try: result.config(text=f"Mean: {mean_from_text(entry.get()):.4g}")
        except ValueError as error: messagebox.showerror("Input error", str(error))
    tk.Button(root, text="Calculate mean", command=calculate).pack(padx=12, pady=8)
    root.mainloop()

if __name__ == "__main__": main()
