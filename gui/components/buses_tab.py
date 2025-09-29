"""
Buses management tab
"""

import tkinter as tk
from tkinter import ttk, messagebox

class BusesTab:
    def __init__(self, parent, db, load_buses_callback):
        self.parent = parent
        self.db = db
        self.load_buses_callback = load_buses_callback
        self.buses_data = []
        
        self.create_widgets()
    
    def create_widgets(self):
        # Buses treeview
        columns = ("Bus ID", "Bus Number", "Capacity", "Type", "Driver", "Conductor", "Status")
        self.buses_tree = ttk.Treeview(self.parent, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.buses_tree.heading(col, text=col)
            self.buses_tree.column(col, width=100)
        
        buses_scrollbar = ttk.Scrollbar(self.parent, orient=tk.VERTICAL, command=self.buses_tree.yview)
        self.buses_tree.configure(yscrollcommand=buses_scrollbar.set)
        
        self.buses_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        buses_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Buses management buttons
        buses_btn_frame = tk.Frame(self.parent)
        buses_btn_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10)
        
        tk.Button(buses_btn_frame, text="Add Bus", width=15,
                 command=self.add_bus).pack(pady=5)
        tk.Button(buses_btn_frame, text="Edit Bus", width=15,
                 command=self.edit_bus).pack(pady=5)
        tk.Button(buses_btn_frame, text="Delete Bus", width=15,
                 command=self.delete_bus).pack(pady=5)
        tk.Button(buses_btn_frame, text="Refresh", width=15,
                 command=self.load_buses_callback).pack(pady=5)
    
    def set_buses_data(self, buses_data):
        """Set buses data and populate treeview"""
        self.buses_data = buses_data
        
        # Clear and populate buses treeview
        for item in self.buses_tree.get_children():
            self.buses_tree.delete(item)
        
        for bus in buses_data:
            driver_name = bus[7] if bus[7] else "Unassigned"
            conductor_name = bus[8] if bus[8] else "Unassigned"
            self.buses_tree.insert("", "end", values=(
                bus[0], bus[1], bus[2], bus[3], driver_name, conductor_name, bus[6]
            ))
    
    def add_bus(self):
        """Add new bus dialog"""
        messagebox.showinfo("Feature", "Add bus functionality would be implemented here.")
    
    def edit_bus(self):
        """Edit selected bus"""
        messagebox.showinfo("Feature", "Edit bus functionality would be implemented here.")
    
    def delete_bus(self):
        """Delete selected bus"""
        messagebox.showinfo("Feature", "Delete bus functionality would be implemented here.")