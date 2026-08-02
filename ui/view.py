import tkinter as tk
from tkinter import ttk, messagebox

class TodoView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Todo Management System")
        self.geometry("900x600")
        self._setup_ui()

    def _setup_ui(self):
        input_frame = ttk.LabelFrame(self, text="Task Entry")
        input_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(input_frame, text="Title:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.title_entry = ttk.Entry(input_frame, width=50)
        self.title_entry.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(input_frame, text="Description:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.desc_entry = ttk.Entry(input_frame, width=50)
        self.desc_entry.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        btn_frame = ttk.Frame(input_frame)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=10)

        self.add_btn = ttk.Button(btn_frame, text="Create")
        self.add_btn.pack(side="left", padx=5)

        self.update_btn = ttk.Button(btn_frame, text="Update Selected")
        self.update_btn.pack(side="left", padx=5)

        list_frame = ttk.Frame(self)
        list_frame.pack(fill="both", expand=True, padx=10, pady=5)

        control_bar = ttk.Frame(list_frame)
        control_bar.pack(fill="x", pady=5)

        ttk.Label(control_bar, text="Order by:").pack(side="left")
        self.sort_var = tk.StringVar(value="-id")
        sort_options = ["id", "-id", "title", "completed", "created", "updated"]
        self.sort_combo = ttk.Combobox(control_bar, textvariable=self.sort_var, values=sort_options, state="readonly", width=12)
        self.sort_combo.pack(side="left", padx=5)

        columns = ("id", "title", "status", "created", "updated")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", selectmode="extended")
        
        self.tree.heading("id", text="ID")
        self.tree.heading("title", text="Title")
        self.tree.heading("status", text="Status")
        self.tree.heading("created", text="Created At")
        self.tree.heading("updated", text="Updated At")

        self.tree.column("id", width=50)
        self.tree.column("status", width=100)
        self.tree.pack(fill="both", expand=True, side="left")

        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        actions_frame = ttk.Frame(self)
        actions_frame.pack(fill="x", padx=10, pady=10)

        self.complete_btn = ttk.Button(actions_frame, text="Mark Completed")
        self.complete_btn.pack(side="left", padx=5)

        self.delete_btn = ttk.Button(actions_frame, text="Delete Selected")
        self.delete_btn.pack(side="left", padx=5)

    def get_form_data(self):
        return self.title_entry.get().strip(), self.desc_entry.get().strip()

    def set_form_data(self, title, description):
        self.title_entry.delete(0, tk.END)
        self.title_entry.insert(0, title)
        self.desc_entry.delete(0, tk.END)
        self.desc_entry.insert(0, description or "")

    def clear_form(self):
        self.title_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)

    def show_error(self, message):
        messagebox.showerror("Error", message)

    def show_info(self, title, message):
        messagebox.showinfo(title, message)
    
    def ask_confirmation(self, title, message):
        return messagebox.askyesno(title, message)