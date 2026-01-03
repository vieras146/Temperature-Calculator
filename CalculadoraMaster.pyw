#!/usr/bin/env python3
import re
import tkinter as tk
from tkinter import messagebox


def is_valid_number(proposed: str) -> bool:
    if proposed == "":
        return True
    return bool(re.match(r"^-?\d*\.?\d*$", proposed))


def main() -> None:
    root = tk.Tk()
    root.title("CALCULATOR 2 ")

    vcmd = (root.register(is_valid_number), '%P')

    tk.Label(root, text="Fahrenheit").grid(row=0, column=0, padx=6, pady=6, sticky='e')
    v1_var = tk.StringVar()
    v2_var = tk.StringVar()

    # flag to avoid recursive updates when one trace updates the other
    updating = {'val': False}

    e1 = tk.Entry(root, textvariable=v1_var, validate='key', validatecommand=vcmd)
    e1.grid(row=0, column=1, padx=6, pady=6)

    tk.Label(root, text="Celsius").grid(row=1, column=0, padx=6, pady=6, sticky='e')
    e2 = tk.Entry(root, textvariable=v2_var, validate='key', validatecommand=vcmd)
    e2.grid(row=1, column=1, padx=6, pady=6)

    def convert_f_to_c(*args) -> None:
        if updating['val']:
            return
        updating['val'] = True
        s = v1_var.get()
        if s in ('', '-', '.', '-.'):
            v2_var.set('')
            updating['val'] = False
            return
        try:
            f = float(s)
        except ValueError:
            v2_var.set('')
            updating['val'] = False
            return
        c = (f - 32.0) * 5.0 / 9.0
        v2_var.set(f"{c:.2f}")
        updating['val'] = False

    def convert_c_to_f(*args) -> None:
        if updating['val']:
            return
        updating['val'] = True
        s = v2_var.get()
        if s in ('', '-', '.', '-.'):
            v1_var.set('')
            updating['val'] = False
            return
        try:
            c = float(s)
        except ValueError:
            v1_var.set('')
            updating['val'] = False
            return
        f = c * 9.0 / 5.0 + 32.0
        v1_var.set(f"{f:.2f}")
        updating['val'] = False

    # Use trace_add if available (newer tkinter); fall back to trace for older versions
    try:
        v1_var.trace_add('write', convert_f_to_c)
        v2_var.trace_add('write', convert_c_to_f)
    except AttributeError:
        v1_var.trace('w', convert_f_to_c)
        v2_var.trace('w', convert_c_to_f)

    def show_values() -> None:
        v1 = e1.get()
        v2 = e2.get()
        messagebox.showinfo('Values', f'Fahrenheit: {v1}\nCelcius: {v2}')

    tk.Button(root, text="Show values", command=show_values).grid(row=2, column=0, columnspan=2, pady=8)

    # set initial size and allow resize
    root.geometry("320x140")
    root.resizable(True, True)

    # allow column 1 (the entry column) to expand
    root.columnconfigure(1, weight=1)
    e1.grid(row=0, column=1, padx=6, pady=6, sticky='we')
    e2.grid(row=1, column=1, padx=6, pady=6, sticky='we')

    root.mainloop()


if __name__ == '__main__':
    main()
