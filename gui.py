import tkinter as tk
from tkinter import filedialog, messagebox

from backup import BackupManager


class BackupGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("File Backup Logger")
        self.window.geometry("550x350")

        self.source_path = ""
        self.destination_path = ""

        self.title_label = tk.Label(
            self.window,
            text="File Backup Logger",
            font=("Arial", 16, "bold")
        )
        self.title_label.pack(pady=10)

        self.source_label = tk.Label(
            self.window,
            text="No source folder selected",
            wraplength=500
        )
        self.source_label.pack(pady=5)

        self.source_button = tk.Button(
            self.window,
            text="Select Source Folder",
            command=self.select_source
        )
        self.source_button.pack(pady=5)

        self.destination_label = tk.Label(
            self.window,
            text="No destination folder selected",
            wraplength=500
        )
        self.destination_label.pack(pady=5)

        self.destination_button = tk.Button(
            self.window,
            text="Select Destination Folder",
            command=self.select_destination
        )
        self.destination_button.pack(pady=5)

        self.backup_type = tk.StringVar(value="copy")

        self.copy_radio = tk.Radiobutton(
            self.window,
            text="Normal Backup",
            variable=self.backup_type,
            value="copy"
        )
        self.copy_radio.pack()

        self.zip_radio = tk.Radiobutton(
            self.window,
            text="ZIP Backup",
            variable=self.backup_type,
            value="zip"
        )
        self.zip_radio.pack()

        self.backup_button = tk.Button(
            self.window,
            text="Start Backup",
            command=self.start_backup
        )
        self.backup_button.pack(pady=20)

    def select_source(self):
        folder = filedialog.askdirectory()

        if folder:
            self.source_path = folder
            self.source_label.config(text=f"Source: {folder}")

    def select_destination(self):
        folder = filedialog.askdirectory()

        if folder:
            self.destination_path = folder
            self.destination_label.config(text=f"Destination: {folder}")

    def start_backup(self):
        if not self.source_path:
            messagebox.showwarning("Warning", "Please select a source folder.")
            return

        if not self.destination_path:
            messagebox.showwarning("Warning", "Please select a destination folder.")
            return

        manager = BackupManager(
            self.source_path,
            self.destination_path,
            self.backup_type.get()
        )

        success, message = manager.run_backup()

        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)

    def run(self):
        self.window.mainloop()