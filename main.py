import tkinter as tk
from tkinter import ttk, messagebox
import requests

# Main Window
root = tk.Tk()
root.title("AI Currency Converter")
root.geometry("500x400")
root.config(bg="#1f1f1f")

title = tk.Label(
    root,
    text="AI Currency Converter",
    font=("Arial", 18, "bold"),
    bg="#1f1f1f",
    fg="white"
)
title.pack(pady=20)

root.mainloop()
import tkinter as tk
from tkinter import ttk, messagebox

# Fixed Exchange Rates
rates = {
    "USD": 1.0,
    "INR": 83.12,
    "EUR": 0.92,
    "GBP": 0.79,
    "JPY": 157.45,
    "AUD": 1.52,
    "CAD": 1.37,
    "SGD": 1.35
}
def convert_currency():
    try:
        amount = float(amount_entry.get())

        from_cur = from_combo.get()
        to_cur = to_combo.get()

        rate = rates[to_cur] / rates[from_cur]

        result = amount * rate

        result_label.config(
            text=f"Result: {amount} {from_cur} = {round(result, 2)} {to_cur}"
        )

    except Exception as e:
        result_label.config(
            text="Result: Error in conversion"
        )

def clear_fields():
    amount_entry.delete(0, tk.END)
    from_combo.current(0)
    to_combo.current(1)
    result_label.config(text="")


# Main Window
root = tk.Tk()
root.title("AI Currency Converter")
root.geometry("500x500")
root.config(bg="#1f1f1f")
root.resizable(False, False)

title = tk.Label(
    root,
    text="AI Currency Converter",
    font=("Arial", 20, "bold"),
    bg="#1f1f1f",
    fg="white"
)
title.pack(pady=15)

amount_label = tk.Label(
    root,
    text="Enter Amount",
    bg="#1f1f1f",
    fg="white",
    font=("Arial", 12)
)
amount_label.pack()

amount_entry = tk.Entry(
    root,
    font=("Arial", 14),
    justify="center"
)
amount_entry.pack(pady=10)
currency_list = list(rates.keys())

from_label = tk.Label(
    root,
    text="From Currency",
    bg="#1f1f1f",
    fg="white",
    font=("Arial", 12)
)
from_label.pack()

from_combo = ttk.Combobox(
    root,
    values=currency_list,
    state="readonly",
    font=("Arial", 12)
)
from_combo.current(0)
from_combo.pack(pady=8)

to_label = tk.Label(
    root,
    text="To Currency",
    bg="#1f1f1f",
    fg="white",
    font=("Arial", 12)
)
to_label.pack()

to_combo = ttk.Combobox(
    root,
    values=currency_list,
    state="readonly",
    font=("Arial", 12)
)
to_combo.current(1)
to_combo.pack(pady=8)

convert_btn = tk.Button(
    root,
    text="Convert",
    command=convert_currency,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20
)
convert_btn.pack(pady=15)

clear_btn = tk.Button(
    root,
    text="Clear",
    command=clear_fields,
    bg="#f44336",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20
)
clear_btn.pack()
result_label = tk.Label(
    root,
    text="Result: ",
    bg="#1f1f1f",
    fg="white",
    font=("Arial", 12, "bold")
)
result_label.pack(pady=10)
# History Section

history_label = tk.Label(
    root,
    text="Conversion History",
    bg="#1f1f1f",
    fg="white",
    font=("Arial", 12, "bold")
)
history_label.pack(pady=5)

history_box = tk.Listbox(
    root,
    width=45,
    height=8,
    bg="#2b2b2b",
    fg="white",
    font=("Arial", 11)
)
history_box.pack(pady=10)


def add_to_history(text):
    history_box.insert(
        tk.END,
        text
    )


old_convert = convert_currency


def convert_with_history():
    old_convert()

    amount = amount_entry.get()
    from_cur = from_combo.get()
    to_cur = to_combo.get()

    if amount:
        add_to_history(
            f"{amount} {from_cur} → {to_cur}"
        )


convert_btn.config(
    command=convert_with_history
)
# Live Exchange Rate Status

api_status = tk.Label(
    root,
    text="AI Currency Engine: Ready",
    bg="#1f1f1f",
    fg="#00ff00",
    font=("Arial", 11, "bold")
)
api_status.pack(pady=10)


def update_status():
    api_status.config(
        text="AI Currency Engine: Active"
    )


update_status()
# Smart Currency Suggestion

suggestion_label = tk.Label(
    root,
    text="Smart Suggestion: Select currencies and enter amount",
    bg="#1f1f1f",
    fg="cyan",
    font=("Arial", 11)
)
suggestion_label.pack(pady=5)


def smart_suggestion(event=None):
    from_cur = from_combo.get()
    to_cur = to_combo.get()

    if from_cur == to_cur:
        suggestion_label.config(
            text="Suggestion: Choose different currencies"
        )
    else:
        suggestion_label.config(
            text=f"Ready to convert {from_cur} → {to_cur}"
        )


from_combo.bind("<<ComboboxSelected>>", smart_suggestion)
to_combo.bind("<<ComboboxSelected>>", smart_suggestion)
# Final UI Enhancements

footer_label = tk.Label(
    root,
    text="Powered by AI Currency Converter",
    bg="#1f1f1f",
    fg="gray",
    font=("Arial", 10)
)
footer_label.pack(pady=15)


# Window Resize Settings

root.resizable(False, False)

# Center Window

window_width = 450
window_height = 650

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (window_height / 2))

root.geometry(
    f"{window_width}x{window_height}+{x}+{y}"
)
# Error Handling Enhancement

def safe_convert():
    try:
        amount = float(amount_entry.get())

        if amount <= 0:
            result_label.config(
                text="Result: Enter valid amount"
            )
            return

        convert_currency()

    except ValueError:
        result_label.config(
            text="Result: Please enter numbers only"
        )


convert_btn.config(
    command=safe_convert
)
# Error Handling Enhancement

def safe_convert():
    try:
        amount = float(amount_entry.get())

        if amount <= 0:
            result_label.config(
                text="Result: Enter valid amount"
            )
            return

        convert_currency()

    except ValueError:
        result_label.config(
            text="Result: Please enter numbers only"
        )


convert_btn.config(
    command=safe_convert
)
# App Information Section

info_label = tk.Label(
    root,
    text="Features:\n✓ Currency Conversion\n✓ Conversion History\n✓ AI Suggestions\n✓ Error Protection",
    bg="#1f1f1f",
    fg="white",
    justify="left",
    font=("Arial", 10)
)
info_label.pack(pady=10)


# Startup Message

print("AI Currency Converter Started Successfully!")
# Final App Configuration

root.title("AI Currency Converter")

# Keyboard Shortcut
root.bind(
    "<Escape>",
    lambda event: root.destroy()
)

# Final Ready Message

print("================================")
print(" AI Currency Converter Ready ")
print(" GitHub Project Completed ")
print("================================")
# Loading Animation

loading_label = tk.Label(
    root,
    text="",
    bg="#1f1f1f",
    fg="orange",
    font=("Arial", 11)
)
loading_label.pack(pady=5)


def show_loading():
    loading_label.config(
        text="AI is processing..."
    )
    root.after(
        1500,
        lambda: loading_label.config(
            text="Ready"
        )
    )


convert_btn.config(
    command=lambda: [
        show_loading(),
        safe_convert()
    ]
)
# Start Application

root.mainloop()