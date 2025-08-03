import tkinter as tk
import time
import threading
import random

class TypeSpeedGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Typing Speed Test")
        self.root.geometry("600x200")

        try:
            with open("text.txt", "r") as file:
                unwanted_chars = '".,'
                self.text_lines = [
                    ''.join(c for c in line.strip() if c not in unwanted_chars)
                    for line in file if line.strip()
                ]
        except FileNotFoundError:
            self.text_lines = ["Sample text to type here"]

        self.sample_text = random.choice(self.text_lines)

        self.sample_label = tk.Label(self.root, text=self.sample_text, wraplength=550, font=("Helvetica", 14))
        self.sample_label.grid(row=0, column=0, columnspan=2, padx=5, pady=5)

        self.input_entry = tk.Entry(self.root, width=60, font=("Helvetica", 14))
        self.input_entry.grid(row=1, column=0, columnspan=2, padx=5, pady=10)
        self.input_entry.bind("<KeyRelease>", self.start)

        self.time_label = tk.Label(self.root, text="Time: 0.0 sec", font=("Helvetica", 12))
        self.time_label.grid(row=2, column=0, padx=5, pady=5)

        self.reset_button = tk.Button(self.root, text="Reset", command=self.reset)
        self.reset_button.grid(row=2, column=1, padx=5, pady=5)

        self.counter = 0
        self.running = False

        self.root.mainloop()

    def start(self, event):
        if not self.running and event.char.isprintable():
            self.running = True
            threading.Thread(target=self.time_thread, daemon=True).start()

        typed = self.input_entry.get()
        target = self.sample_label.cget("text")

        if target.startswith(typed):
            self.input_entry.config(fg="black")
        else:
            self.input_entry.config(fg="red")

        if typed == target:
            self.running = False
            self.input_entry.config(fg="green")

    def time_thread(self):
        self.counter = 0
        while self.running:
            time.sleep(0.1)
            self.counter += 0.1
            self.time_label.config(text=f"Time: {self.counter:.1f} sec")

    def reset(self):
        self.running = False
        self.counter = 0
        self.input_entry.delete(0, tk.END)
        self.input_entry.config(fg="black")
        self.sample_text = random.choice(self.text_lines)
        self.sample_label.config(text=self.sample_text)
        self.time_label.config(text="Time: 0.0 sec")

TypeSpeedGUI()
