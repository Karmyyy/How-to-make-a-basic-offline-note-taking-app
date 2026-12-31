#!/usr/bin/env python3

import tkinter as tk
from tkinter import filedialog
from pathlib import Path

# Default notes directory
NOTES_DIR = Path.home() / "Documents" / "OfflineNotes"
NOTES_DIR.mkdir(parents=True, exist_ok=True)

# Application window
window = tk.Tk()
window.title("Offline Notes v0.2")
window.geometry("900x600")
window.configure(bg="#1e1e1e")


# Save notes
def save_note(event=None):
    path = filedialog.asksaveasfilename(
        initialdir=str(NOTES_DIR),
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")]
    )

    if path:
        with open(path, "w", encoding="utf-8") as file:
            file.write(editor.get("1.0", "end-1c"))


# Open notes
def open_note(event=None):
    path = filedialog.askopenfilename(
        initialdir=str(NOTES_DIR),
        filetypes=[("Text files", "*.txt")]
    )

    if path:
        with open(path, "r", encoding="utf-8") as file:
            editor.delete("1.0", tk.END)
            editor.insert("1.0", file.read())


# Menu bar
menu_bar = tk.Menu(window)
file_menu = tk.Menu(menu_bar, tearoff=0)

file_menu.add_command(label="Open", command=open_note)
file_menu.add_command(label="Save", command=save_note)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=window.destroy)

menu_bar.add_cascade(label="File", menu=file_menu)
window.config(menu=menu_bar)


# Text editor
editor = tk.Text(
    window,
    bg="#1e1e1e",
    fg="#ffffff",
    insertbackground="#ffffff",
    font=("Monospace", 12),
    wrap="word",
    padx=15,
    pady=15,
    relief="flat"
)

editor.pack(expand=True, fill="both")


# Keyboard shortcuts
window.bind("<Control-s>", save_note)
window.bind("<Control-o>", open_note)

editor.focus_set()

# Run application
window.mainloop()
