"""
Routes management tab
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json

class RoutesTab:
    def __init__(self, parent, db, load_routes_callback):
        self.parent = parent
        self.db = db
        self.load_routes_callback = load_routes_callback
        self.routes_data = []
        
        self.create_widgets()
    
    def create_widgets(self):
        # Routes treeview
        columns = ("Route ID", "Origin", "Destination", "Distance", "Duration", "Fare")
        self.routes_tree = ttk.Treeview(self.parent, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.routes_tree.heading(col, text=col)
            self.routes_tree.column(col, width=120)
        
        routes_scrollbar = ttk.Scrollbar(self.parent, orient=tk.VERTICAL, command=self.routes_tree.yview)
        self.routes_tree.configure(yscrollcommand=routes_scrollbar.set)
        
        self.routes_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        routes_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Routes management buttons
        routes_btn_frame = tk.Frame(self.parent)
        routes_btn_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10)
        
        tk.Button(routes_btn_frame, text="Add Route", width=15, 
                 command=self.add_route).pack(pady=5)
        tk.Button(routes_btn_frame, text="Edit Route", width=15,
                 command=self.edit_route).pack(pady=5)
        tk.Button(routes_btn_frame, text="Delete Route", width=15,
                 command=self.delete_route).pack(pady=5)
        tk.Button(routes_btn_frame, text="Refresh", width=15,
                 command=self.load_routes_callback).pack(pady=5)
    
    def set_routes_data(self, routes_data):
        """Set routes data and populate treeview"""
        self.routes_data = routes_data
        
        # Clear and populate routes treeview
        for item in self.routes_tree.get_children():
            self.routes_tree.delete(item)
        
        for route in routes_data:
            self.routes_tree.insert("", "end", values=route[:6])  # Exclude stops JSON
    
    def add_route(self):
        """Add new route dialog"""
        dialog = tk.Toplevel(self.parent)
        dialog.title("Add New Route")
        dialog.geometry("400x300")
        dialog.transient(self.parent)
        dialog.grab_set()
        
        # Form fields
        tk.Label(dialog, text="Route ID:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        route_id_entry = tk.Entry(dialog, width=30)
        route_id_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Origin:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        origin_entry = tk.Entry(dialog, width=30)
        origin_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Destination:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        destination_entry = tk.Entry(dialog, width=30)
        destination_entry.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Distance (km):").grid(row=3, column=0, sticky=tk.W, padx=5, pady=5)
        distance_entry = tk.Entry(dialog, width=30)
        distance_entry.grid(row=3, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Duration (min):").grid(row=4, column=0, sticky=tk.W, padx=5, pady=5)
        duration_entry = tk.Entry(dialog, width=30)
        duration_entry.grid(row=4, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Fare (Rs.):").grid(row=5, column=0, sticky=tk.W, padx=5, pady=5)
        fare_entry = tk.Entry(dialog, width=30)
        fare_entry.grid(row=5, column=1, padx=5, pady=5)
        
        def save_route():
            try:
                conn = self.db.get_connection()
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO routes VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (
                    route_id_entry.get(),
                    origin_entry.get(),
                    destination_entry.get(),
                    float(distance_entry.get()),
                    int(duration_entry.get()),
                    json.dumps([]),  # Empty stops list
                    float(fare_entry.get())
                ))
                conn.commit()
                conn.close()
                
                messagebox.showinfo("Success", "Route added successfully!")
                dialog.destroy()
                self.load_routes_callback()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add route: {str(e)}")
        
        tk.Button(dialog, text="Save", bg="green", fg="white", 
                 command=save_route).grid(row=6, column=0, pady=20)
        tk.Button(dialog, text="Cancel", 
                 command=dialog.destroy).grid(row=6, column=1, pady=20)
    
    def edit_route(self):
        """Edit selected route"""
        selected = self.routes_tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a route to edit.")
            return
        
        messagebox.showinfo("Feature", "Edit route functionality would be implemented here.")
    
    def delete_route(self):
        """Delete selected route"""
        selected = self.routes_tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a route to delete.")
            return
        
        route_values = self.routes_tree.item(selected[0])['values']
        route_id = route_values[0]
        
        if messagebox.askyesno("Confirm Delete", f"Delete route {route_id}?"):
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM routes WHERE route_id = ?", (route_id,))
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Success", "Route deleted successfully!")
            self.load_routes_callback()