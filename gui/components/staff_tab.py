"""
Staff management tab
"""

import tkinter as tk
from tkinter import ttk, messagebox

class StaffTab:
    def __init__(self, parent, db, load_staff_callback):
        self.parent = parent
        self.db = db
        self.load_staff_callback = load_staff_callback
        self.staff_data = []
        
        self.create_widgets()
    
    def create_widgets(self):
        # Staff treeview
        columns = ("Staff ID", "Name", "Role", "License", "Phone", "Salary")
        self.staff_tree = ttk.Treeview(self.parent, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.staff_tree.heading(col, text=col)
            self.staff_tree.column(col, width=120)
        
        staff_scrollbar = ttk.Scrollbar(self.parent, orient=tk.VERTICAL, command=self.staff_tree.yview)
        self.staff_tree.configure(yscrollcommand=staff_scrollbar.set)
        
        self.staff_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        staff_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Staff management buttons
        staff_btn_frame = tk.Frame(self.parent)
        staff_btn_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10)
        
        tk.Button(staff_btn_frame, text="Add Staff", width=15,
                 command=self.add_staff).pack(pady=5)
        tk.Button(staff_btn_frame, text="Edit Staff", width=15,
                 command=self.edit_staff).pack(pady=5)
        tk.Button(staff_btn_frame, text="Delete Staff", width=15,
                 command=self.delete_staff).pack(pady=5)
        tk.Button(staff_btn_frame, text="Refresh", width=15,
                 command=self.load_staff_callback).pack(pady=5)
    
    def set_staff_data(self, staff_data):
        """Set staff data and populate treeview"""
        self.staff_data = staff_data
        
        # Clear and populate staff treeview
        for item in self.staff_tree.get_children():
            self.staff_tree.delete(item)
        
        for member in staff_data:
            self.staff_tree.insert("", "end", values=member)
    
    def add_staff(self):
        """Add new staff dialog"""
        messagebox.showinfo("Feature", "Add staff functionality would be implemented here.")
    
    def edit_staff(self):
        """Edit selected staff"""
        messagebox.showinfo("Feature", "Edit staff functionality would be implemented here.")
    
    def delete_staff(self):
        """Delete selected staff"""
        messagebox.showinfo("Feature", "Delete staff functionality would be implemented here.")