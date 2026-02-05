import tkinter as tk
from tkinter import messagebox
from app.database import init_db
from app.auth import check_pin, set_pin

class ShopApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Shop Payment & Installment Management System')
        self.geometry('1000x600')
        self.resizable(False, False)
        self.theme = 'light'
        self.pin_authenticated = False
        self.show_login()

    def show_login(self):
        self.clear_widgets()
        self.login_frame = tk.Frame(self)
        self.login_frame.pack(expand=True)
        tk.Label(self.login_frame, text='Enter PIN', font=('Arial', 16)).pack(pady=10)
        self.pin_entry = tk.Entry(self.login_frame, show='*', font=('Arial', 16))
        self.pin_entry.pack(pady=10)
        tk.Button(self.login_frame, text='Login', command=self.handle_login).pack(pady=10)
        tk.Button(self.login_frame, text='Set/Reset PIN', command=self.show_set_pin).pack(pady=5)

    def show_set_pin(self):
        self.clear_widgets()
        self.setpin_frame = tk.Frame(self)
        self.setpin_frame.pack(expand=True)
        tk.Label(self.setpin_frame, text='Set New PIN', font=('Arial', 16)).pack(pady=10)
        self.new_pin_entry = tk.Entry(self.setpin_frame, show='*', font=('Arial', 16))
        self.new_pin_entry.pack(pady=10)
        tk.Button(self.setpin_frame, text='Save PIN', command=self.handle_set_pin).pack(pady=10)
        tk.Button(self.setpin_frame, text='Back', command=self.show_login).pack(pady=5)

    def handle_login(self):
        pin = self.pin_entry.get()
        if check_pin(pin):
            self.pin_authenticated = True
            self.show_dashboard()
        else:
            messagebox.showerror('Error', 'Invalid PIN!')

    def handle_set_pin(self):
        pin = self.new_pin_entry.get()
        if len(pin) < 4:
            messagebox.showerror('Error', 'PIN must be at least 4 digits!')
            return
        set_pin(pin)
        messagebox.showinfo('Success', 'PIN set successfully!')
        self.show_login()

    def show_dashboard(self):
        self.clear_widgets()
        self.dashboard_frame = tk.Frame(self)
        self.dashboard_frame.pack(fill='both', expand=True)
        tk.Label(self.dashboard_frame, text='Dashboard', font=('Arial', 20)).pack(pady=20)
        # TODO: Add navigation and main features here
        tk.Button(self.dashboard_frame, text='Logout', command=self.logout).pack(side='bottom', pady=10)

    def logout(self):
        self.pin_authenticated = False
        self.show_login()

    def clear_widgets(self):
        for widget in self.winfo_children():
            widget.destroy()

def main():
    init_db()
    app = ShopApp()
    app.mainloop()

if __name__ == '__main__':
    main()
