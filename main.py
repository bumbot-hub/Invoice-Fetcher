import tkinter as tk
from src.gui import InvoiceFetcherGUI, LoginPopUp


def main():
    def dummy_fetch(start, end):
        print(f"Fetching invoices from {start.date()} to {end.date()}...")

    root = tk.Tk()
    app = InvoiceFetcherGUI(root, dummy_fetch)
    popup = LoginPopUp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
