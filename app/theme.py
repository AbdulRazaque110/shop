import tkinter as tk

class ThemeManager:
    LIGHT = {
        'bg': '#f5f5f5',
        'fg': '#222',
        'button_bg': '#e0e0e0',
        'button_fg': '#222',
    }
    DARK = {
        'bg': '#222',
        'fg': '#f5f5f5',
        'button_bg': '#444',
        'button_fg': '#f5f5f5',
    }

    def __init__(self, app):
        self.app = app
        self.theme = 'light'
        self.apply_theme()

    def toggle_theme(self):
        self.theme = 'dark' if self.theme == 'light' else 'light'
        self.apply_theme()

    def apply_theme(self):
        theme = self.LIGHT if self.theme == 'light' else self.DARK
        self.app.configure(bg=theme['bg'])
        for widget in self.app.winfo_children():
            self._apply_widget_theme(widget, theme)

    def _apply_widget_theme(self, widget, theme):
        if isinstance(widget, (tk.Frame, tk.Label, tk.Entry, tk.Button)):
            widget.configure(bg=theme['bg'], fg=theme['fg'])
            if isinstance(widget, tk.Button):
                widget.configure(bg=theme['button_bg'], fg=theme['button_fg'])
        for child in widget.winfo_children():
            self._apply_widget_theme(child, theme)
