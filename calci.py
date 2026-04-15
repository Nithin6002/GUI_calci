import tkinter as tk
import math

# -------------------------------
# Global expression
# -------------------------------
expr = ""

# -------------------------------
# Functions
# -------------------------------
def press(key):
    global expr
    expr += str(key)
    display.set(expr)

def clear():
    global expr
    expr = ""
    display.set("")

def backspace():
    global expr
    expr = expr[:-1]
    display.set(expr)

def equal():
    global expr
    try:
        result = str(eval(expr))
        display.set(result)
        expr = result
    except:
        display.set("Error")
        expr = ""

def scientific(op):
    global expr
    try:
        result = ""
        val = float(eval(expr))  

        if op == "sin":
            result = str(round(math.sin(math.radians(val)), 6))
        elif op == "cos":
            result = str(round(math.cos(math.radians(val)), 6))
        elif op == "tan":
            result = str(round(math.tan(math.radians(val)), 6))
        elif op == "sqrt":
            result = str(round(math.sqrt(val), 6))

        display.set(result)
        expr = result

    except:
        display.set("Error")
        expr = ""

def on_key(event):
    key = event.char

    if key.isdigit() or key in "+-*/().":
        press(key)
    elif key == "\r":
        equal()
    elif key == "\x08":  # backspace
        backspace()

# -------------------------------
# Hover effect
# -------------------------------
def on_enter(e):
    e.widget['background'] = '#444'

def on_leave(e):
    e.widget['background'] = '#222'

# -------------------------------
# Create window
# -------------------------------
root = tk.Tk()
root.title("buddhuuuuuuu")
root.geometry("350x500")
root.config(bg="#111")

display = tk.StringVar()

# -------------------------------
# Display box
# -------------------------------
entry = tk.Entry(root, textvariable=display, font=("Arial", 20),
                 bg="#000", fg="#0f0", justify="right", bd=8)
entry.pack(fill="both", padx=10, pady=10)

# -------------------------------
# Clear Button (Large)
# -------------------------------
clear_frame = tk.Frame(root, bg="#111")
clear_frame.pack()

btn_clear = tk.Button(clear_frame, text="CLEAR", command=clear,
                      width=30, height=2, bg="#aa0000", fg="white",
                      font=("Arial", 12, "bold"))
btn_clear.pack(pady=5)

btn_clear.bind("<Enter>", on_enter)
btn_clear.bind("<Leave>", on_leave)


# -------------------------------
# Frames for clean UI
# -------------------------------
frame_scientific = tk.Frame(root, bg="#111")
frame_scientific.pack()

frame_numbers = tk.Frame(root, bg="#111")
frame_numbers.pack()

frame_operators = tk.Frame(root, bg="#111")
frame_operators.pack()

# -------------------------------
# Scientific Buttons
# -------------------------------
scientific_buttons = [
    ("sin", lambda: scientific("sin")),
    ("cos", lambda: scientific("cos")),
    ("tan", lambda: scientific("tan")),
    ("√", lambda: scientific("sqrt")),
]

for (txt, cmd) in scientific_buttons:
    btn = tk.Button(frame_scientific, text=txt, command=cmd,
                    width=8, height=2, bg="#222", fg="white",
                    font=("Arial", 12))
    btn.pack(side="left", padx=5, pady=5)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# -------------------------------
# Number Buttons
# -------------------------------
buttons = [
    ("7", 1), ("8", 1), ("9", 1),
    ("4", 2), ("5", 2), ("6", 2),
    ("1", 3), ("2", 3), ("3", 3),
    ("0", 4)
]

row_frames = {1: tk.Frame(frame_numbers, bg="#111"),
              2: tk.Frame(frame_numbers, bg="#111"),
              3: tk.Frame(frame_numbers, bg="#111"),
              4: tk.Frame(frame_numbers, bg="#111")}

for num, r in buttons:
    row_frames[r].pack()
    btn = tk.Button(row_frames[r], text=num, command=lambda x=num: press(x),
                    width=8, height=2, bg="#222", fg="white",
                    font=("Arial", 12))
    btn.pack(side="left", padx=5, pady=5)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# -------------------------------
# Operators + Special buttons
# -------------------------------
ops = [
    ("+", "+"), ("-", "-"), ("*", "*"), ("/", "/"),
    ("(", "("), (")", ")"), (".", "."),
    ("⌫", backspace), ("C", clear), ("=", equal)
]

for txt, action in ops:
    btn = tk.Button(frame_operators,
                    text=txt,
                    command=(lambda x=action: press(x) if isinstance(x, str) else x()),
                    width=8, height=2, bg="#333", fg="white",
                    font=("Arial", 12))
    btn.pack(side="left", padx=5, pady=5)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# -------------------------------
# Keyboard binding
# -------------------------------
root.bind("<Key>", on_key)

root.mainloop()