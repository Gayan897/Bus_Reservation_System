"""
Bus tracking tab
"""

import tkinter as tk
from tkinter import ttk, messagebox
import random
import threading
import time
import json
from database.models import Route

class TrackingTab:
    def __init__(self, parent, db, bus_tracker, routes_data, buses_data):
        self.parent = parent
        self.db = db
        self.bus_tracker = bus_tracker
        self.routes_data = routes_data
        self.buses_data = buses_data
        
        self.create_widgets()
        self.start_tracking_simulation()
    
    def create_widgets(self):
        # Controls frame
        controls_frame = tk.Frame(self.parent)
        controls_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Button(controls_frame, text="Start Demo Trip", bg="green", fg="white",
                 command=self.start_demo_trip).pack(side=tk.LEFT, padx=5)
        tk.Button(controls_frame, text="Refresh Tracking", bg="blue", fg="white",
                 command=self.refresh_tracking).pack(side=tk.LEFT, padx=5)
        
        # Status label
        self.status_label = tk.Label(controls_frame, text="", fg="blue")
        self.status_label.pack(side=tk.RIGHT, padx=10)
        
        # Tracking display
        self.tracking_text = tk.Text(self.parent, height=25, width=80)
        tracking_scroll = ttk.Scrollbar(self.parent, orient=tk.VERTICAL, command=self.tracking_text.yview)
        self.tracking_text.configure(yscrollcommand=tracking_scroll.set)
        
        self.tracking_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=5)
        tracking_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Initial refresh
        self.refresh_tracking()
    
    def set_routes_data(self, routes_data):
        """Update routes data"""
        self.routes_data = routes_data
        self.update_status_label()
    
    def set_buses_data(self, buses_data):
        """Update buses data"""
        self.buses_data = buses_data
        self.update_status_label()
    
    def update_status_label(self):
        """Update the status label with current data counts"""
        routes_count = len(self.routes_data) if self.routes_data else 0
        buses_count = len(self.buses_data) if self.buses_data else 0
        self.status_label.config(text=f"Routes: {routes_count} | Buses: {buses_count}")
    
    def start_demo_trip(self):
        """Start a demo bus trip for tracking"""
        if not self.routes_data:
            messagebox.showwarning("No Routes", "No routes available for demo. Please check if routes are loaded.")
            return
        
        if not self.buses_data:
            messagebox.showwarning("No Buses", "No buses available for demo. Please check if buses are loaded.")
            return
        
        try:
            # Select random route and bus
            route_data = random.choice(self.routes_data)
            
            # Parse stops from JSON string
            stops = []
            try:
                if route_data[5]:  # stops field
                    stops = json.loads(route_data[5])
            except (json.JSONDecodeError, TypeError):
                # If JSON parsing fails, use empty list
                stops = []
            
            route = Route(
                route_id=route_data[0],
                origin=route_data[1],
                destination=route_data[2],
                distance=route_data[3],
                duration=route_data[4],
                stops=stops,
                fare=route_data[6]
            )
            
            bus_data = random.choice(self.buses_data)
            bus_id = bus_data[0]
            
            # Start tracking
            self.bus_tracker.start_trip(bus_id, route)
            
            messagebox.showinfo("Demo Started", 
                               f"Demo trip started for Bus {bus_data[1]} on route {route.origin} → {route.destination}")
            
            self.refresh_tracking()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start demo trip: {str(e)}")
    
    def refresh_tracking(self):
        """Refresh bus tracking display"""
        self.tracking_text.delete(1.0, tk.END)
        self.tracking_text.insert(tk.END, "🚌 REAL-TIME BUS TRACKING\n")
        self.tracking_text.insert(tk.END, "=" * 50 + "\n\n")
        
        if not self.bus_tracker.active_trips:
            self.tracking_text.insert(tk.END, "No active trips at the moment.\n")
            self.tracking_text.insert(tk.END, "Click 'Start Demo Trip' to simulate a bus journey.\n\n")
            
            # Show available data
            routes_count = len(self.routes_data) if self.routes_data else 0
            buses_count = len(self.buses_data) if self.buses_data else 0
            
            self.tracking_text.insert(tk.END, f"Available Routes: {routes_count}\n")
            self.tracking_text.insert(tk.END, f"Available Buses: {buses_count}\n")
            
            if routes_count == 0:
                self.tracking_text.insert(tk.END, "\n⚠️  No routes found in database!\n")
                self.tracking_text.insert(tk.END, "Please check if the database was initialized properly.\n")
            
            if buses_count == 0:
                self.tracking_text.insert(tk.END, "\n⚠️  No buses found in database!\n")
                self.tracking_text.insert(tk.END, "Please check if the database was initialized properly.\n")
            
            return
        
        for bus_id, trip_info in self.bus_tracker.active_trips.items():
            location_info = self.bus_tracker.get_bus_location(bus_id)
            
            # Find bus details
            bus_info = None
            for bus in self.buses_data:
                if bus[0] == bus_id:
                    bus_info = bus
                    break
            
            if bus_info:
                self.tracking_text.insert(tk.END, f"🚍 Bus: {bus_info[1]} ({bus_info[3]})\n")
                self.tracking_text.insert(tk.END, f"Route: {trip_info['route'].origin} → {trip_info['route'].destination}\n")
                self.tracking_text.insert(tk.END, f"Current Location: {location_info['location']}\n")
                self.tracking_text.insert(tk.END, f"Status: {location_info['status']}\n")
                self.tracking_text.insert(tk.END, f"Progress: {location_info['progress']:.1f}%\n")
                
                if 'eta' in location_info:
                    self.tracking_text.insert(tk.END, f"ETA: {location_info['eta']}\n")
                
                # Progress bar
                progress_bar = "█" * int(location_info['progress'] / 5) + "░" * (20 - int(location_info['progress'] / 5))
                self.tracking_text.insert(tk.END, f"Progress: [{progress_bar}]\n")
                self.tracking_text.insert(tk.END, "-" * 40 + "\n\n")
    
    def start_tracking_simulation(self):
        """Start background tracking updates"""
        def update_tracking():
            while True:
                time.sleep(10)  # Update every 10 seconds
                if self.bus_tracker.active_trips:
                    self.parent.after(0, self.refresh_tracking)
        
        tracking_thread = threading.Thread(target=update_tracking, daemon=True)
        tracking_thread.start()