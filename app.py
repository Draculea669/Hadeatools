import tkinter as tk
from tkinter import messagebox, scrolledtext

try:
    import customtkinter as ctk
except ImportError:
    ctk = None

from .system_info import export_report, get_system_info
from .network import network_diagnostics
from .windows_tools import WINDOWS_TOOLS, open_tool


class HadesToolsApp:
    def __init__(self):
        if ctk:
            ctk.set_appearance_mode("dark")
            ctk.set_default_color_theme("dark-blue")
            self.root = ctk.CTk()
            Button = ctk.CTkButton
            Frame = ctk.CTkFrame
        else:
            self.root = tk.Tk()
            Button = tk.Button
            Frame = tk.Frame

        self.root.title("HadesTools - Windows Admin Toolkit")
        self.root.geometry("900x600")
        self.data = {}

        container = Frame(self.root)
        container.pack(fill="both", expand=True, padx=12, pady=12)

        self.output = scrolledtext.ScrolledText(container, wrap=tk.WORD)
        self.output.pack(fill="both", expand=True, side="right", padx=8)

        sidebar = Frame(container)
        sidebar.pack(fill="y", side="left")

        Button(sidebar, text="System Info", command=self.show_system_info).pack(fill="x", pady=4)
        Button(sidebar, text="Network Diagnostics", command=self.show_network).pack(fill="x", pady=4)
        Button(sidebar, text="Export Report", command=self.export_current).pack(fill="x", pady=4)

        for tool_name in WINDOWS_TOOLS:
            Button(sidebar, text=tool_name, command=lambda n=tool_name: open_tool(n)).pack(fill="x", pady=2)

    def write(self, text: str):
        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, text)

    def show_system_info(self):
        self.data = get_system_info()
        self.write("\n".join(f"{k}: {v}" for k, v in self.data.items()))

    def show_network(self):
        self.data = network_diagnostics()
        self.write("\n\n".join(f"--- {k} ---\n{v}" for k, v in self.data.items()))

    def export_current(self):
        if not self.data:
            self.show_system_info()
        paths = export_report(self.data)
        messagebox.showinfo("Exported", "Reports saved:\n" + "\n".join(paths.values()))

    def run(self):
        self.root.mainloop()


def main():
    app = HadesToolsApp()
    app.run()
