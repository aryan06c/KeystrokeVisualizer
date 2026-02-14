import tkinter as tk
from datetime import datetime

LOG_FILE = "keystroke_log.txt"

def log_key(event):
    key = event.keysym

    if key == "space":
        key = " "
    elif key == "Return":
        key = "\n"
    elif len(key) > 1:
        key = f"[{key}]"

    text_area.insert(tk.END, key)

    with open(LOG_FILE, "a") as f:
        f.write(key)

def clear_log():
    text_area.delete("1.0", tk.END)

def start_new_log():
    with open(LOG_FILE, "a") as f:
        f.write(f"\n\n--- New Session: {datetime.now()} ---\n")

root = tk.Tk()
root.title("Keystroke Visualizer (Foreground Only)")
root.geometry("500x300")

notice = tk.Label(root, text="Keys typed in THIS window will be recorded.", fg="red")
notice.pack()

text_area = tk.Text(root, height=10)
text_area.pack(fill="both", expand=True)

clear_button = tk.Button(root, text="Clear Display", command=clear_log)
clear_button.pack()

root.bind("<Key>", log_key)

start_new_log()
root.mainloop()
