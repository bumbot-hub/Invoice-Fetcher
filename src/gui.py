import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime


class InvoiceFetcherGUI:
    def __init__(self, master, fetch_function):
        self.master = master
        self.master.title("Invoice Fetcher")
        self.master.geometry("400x200")

        self.fetch_function = fetch_function

        # Date range | select
        tk.Label(master, text="Okres dat").pack(pady=(10, 0))
        self.mode_var = tk.StringVar()
        self.mode_select = ttk.Combobox(master, textvariable=self.mode_var, state="readonly")
        self.mode_select['values'] = ["Ostatnie 30 dni", "Wybrany okres", "coś"]
        self.mode_select.current(0)  # default mode
        self.mode_select.pack(pady=(0,10))
        self.mode_select.bind("<<ComboboxSelectded>>", lambda e: self.toggle_date_fields())

        # Start date
        tk.Label(master, text="Początkowa data (DD-MM-YYYY):")
        self.start_entry = tk.Entry(master)
        self.start_entry.pack(pady=(0, 10))

        # End date
        tk.Label(master, text="Końcowa data (DD-MM-YYYY):")
        self.end_entry = tk.Entry(master)
        self.end_entry.pack(pady=(0, 10))

        # Download folder
        tk.Label(master, text="Folder do zapisania faktur:").pack(pady=(10, 0))
        self.folder_path_var = tk.StringVar()
        folder_frame = tk.Frame(master)
        folder_frame.pack(pady=(0, 10))
        tk.Entry(folder_frame, textvariable=self.folder_path_var, width=30).pack(side=tk.LEFT)
        tk.Button(folder_frame, text="Wybierz...", command=self.choose_folder).pack(side=tk.LEFT, padx=5)

        # Printing checkbox
        self.print_var = tk.BooleanVar()
        tk.Checkbutton(master, text="Chcesz wydrukować faktury?", variable=self.print_var).pack(pady=(0, 10))

        # --- Fetch Button ---
        self.fetch_button = tk.Button(master, text="Fetch Invoices", command=self.on_fetch)
        self.fetch_button.pack(pady=20)

    def toggle_date_fields(self):
        if self.mode_var.get() == "Wybrany okres":
            self.start_label.pack()
            self.start_entry.pack()
            self.end_label.pack()
            self.end_entry.pack()
        else:
            self.start_label.pack_forget()
            self.start_entry.pack_forget()
            self.end_label.pack_forget()
            self.end_entry.pack_forget()

    def choose_folder(self):
        from tkinter import filedialog
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.folder_path_var.set(folder_selected)

    def validate_date(self, date_text):
        try:
            return datetime.strptime(date_text, "%Y-%m-%d")
        except ValueError:
            return None

    def on_fetch(self):
        start_date = self.validate_date(self.start_entry.get())
        end_date = self.validate_date(self.end_entry.get())

        if not start_date or not end_date:
            messagebox.showerror("Error", "Please enter valid dates in YYYY-MM-DD format.")
            return

        if start_date > end_date:
            messagebox.showerror("Error", "Start date cannot be after end date.")
            return

        try:
            self.fetch_function(start_date, end_date)
            messagebox.showinfo("Success", "Invoices fetched successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{e}")


class LoginPopUp:
    def __init__(self, parent):
        self.result = None

        self.window = tk.Toplevel(parent)
        self.window.title("Sign in to autopay service")
        self.window.geometry("300x180")
        self.window.resizable(False, False)

        #Block main window
        self.window.transient(parent)
        self.window.grab_set()

        tk.Label(self.window, text="Login:").pack(pady=(15, 0))
        self.login_entry = tk.Entry(self.window)
        self.login_entry.pack(pady=(0, 10))

        tk.Label(self.window, text="Hasło:").pack(pady=(15, 0))
        self.password_entry = tk.Entry(self.window)
        self.password_entry.pack(pady=(0, 10))

        button_frame = tk.Frame(self.window)
        button_frame.pack()

        tk.Button(button_frame, text="Zaloguj", command=self.on_confirm).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Anuluj", command=self.on_cancel).pack(side=tk.RIGHT, padx=5)

        self.window.bind("<Return>", lambda event: self.on_confirm())
        self.login_entry.focus()

        parent.wait_window(self.window)

    def on_confirm(self):
        login = self.login_entry.get().strip()
        password = self.password_entry.get().strip()

        if not login or not password:
            messagebox.showerror("Błąd", "Wpisz login i hasło")
            return

        self.result = (login, password)
        self.window.destroy()

    def on_cancel(self):
        self.window.destroy()
