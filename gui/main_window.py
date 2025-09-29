"""
Main window for the Bus Reservation System
"""

import tkinter as tk
from tkinter import ttk

from database.database_manager import DatabaseManager
from services.bus_tracker import BusTracker

# Import components directly to avoid circular imports
try:
    from gui.components.booking_tab import BookingTab
    from gui.components.routes_tab import RoutesTab
    from gui.components.buses_tab import BusesTab
    from gui.components.staff_tab import StaffTab
    from gui.components.bookings_tab import BookingsTab
    from gui.components.tracking_tab import TrackingTab
except ImportError:
    # Fallback for development
    from .components.booking_tab import BookingTab
    from .components.routes_tab import RoutesTab
    from .components.buses_tab import BusesTab
    from .components.staff_tab import StaffTab
    from .components.bookings_tab import BookingsTab
    from .components.tracking_tab import TrackingTab

class BusReservationSystem:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Bus Reservation System")
        self.root.geometry("1200x800")
        
        self.db = DatabaseManager()
        self.bus_tracker = BusTracker()
        
        # Data storage
        self.routes_data = []
        self.buses_data = []
        self.staff_data = []
        self.bookings_data = []
        
        # Style configuration
        self.configure_styles()
        self.create_main_interface()
        self.load_data()
    
    def configure_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.configure("Title.TLabel", font=("Arial", 16, "bold"))
        style.configure("Header.TLabel", font=("Arial", 12, "bold"))
    
    def create_main_interface(self):
        """Create the main application interface"""
        # Main title
        title_label = ttk.Label(self.root, text="🚌 Bus Reservation System", 
                               style="Title.TLabel")
        title_label.pack(pady=10)
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Create tabs
        self.create_tabs()
    
    def create_tabs(self):
        """Create all application tabs"""
        # Booking tab
        self.booking_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.booking_frame, text="New Booking")
        self.booking_tab = BookingTab(self.booking_frame, self.db, self.load_bookings)
        
        # Routes tab
        self.routes_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.routes_frame, text="Routes")
        self.routes_tab = RoutesTab(self.routes_frame, self.db, self.load_routes)
        
        # Buses tab
        self.buses_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.buses_frame, text="Buses")
        self.buses_tab = BusesTab(self.buses_frame, self.db, self.load_buses)
        
        # Staff tab
        self.staff_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.staff_frame, text="Staff")
        self.staff_tab = StaffTab(self.staff_frame, self.db, self.load_staff)
        
        # Bookings tab
        self.bookings_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.bookings_frame, text="Bookings")
        self.bookings_tab = BookingsTab(self.bookings_frame, self.db, self.load_bookings)
        
        # Tracking tab - Initialize with empty data first
        self.tracking_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.tracking_frame, text="Bus Tracking")
        self.tracking_tab = TrackingTab(self.tracking_frame, self.db, self.bus_tracker, 
                                      self.routes_data, self.buses_data)
    
    def load_data(self):
        """Load all data from database"""
        self.load_routes()
        self.load_buses()
        self.load_staff()
        self.load_bookings()
        # Update tracking tab with loaded data
        self.update_tracking_tab_data()
    
    def load_routes(self):
        """Load routes from database"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM routes")
        self.routes_data = cursor.fetchall()
        conn.close()
        
        # Update relevant components
        self.booking_tab.set_routes_data(self.routes_data)
        self.routes_tab.set_routes_data(self.routes_data)
    
    def load_buses(self):
        """Load buses from database"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT b.*, d.name as driver_name, c.name as conductor_name 
            FROM buses b 
            LEFT JOIN staff d ON b.driver_id = d.staff_id 
            LEFT JOIN staff c ON b.conductor_id = c.staff_id
        """)
        self.buses_data = cursor.fetchall()
        conn.close()
        
        # Update relevant components
        self.booking_tab.set_buses_data(self.buses_data)
        self.buses_tab.set_buses_data(self.buses_data)
    
    def load_staff(self):
        """Load staff from database"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM staff")
        self.staff_data = cursor.fetchall()
        conn.close()
        
        # Update relevant components
        self.staff_tab.set_staff_data(self.staff_data)
    
    def load_bookings(self):
        """Load bookings from database"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT b.booking_id, b.passenger_name, b.phone, b.email, 
                   b.route_id, b.bus_id, b.seat_numbers, b.booking_date, 
                   b.journey_date, b.total_fare, b.payment_status, b.booking_status,
                   r.origin, r.destination
            FROM bookings b 
            JOIN routes r ON b.route_id = r.route_id 
            ORDER BY b.booking_date DESC
        """)
        self.bookings_data = cursor.fetchall()
        conn.close()
        
        # Update relevant components
        self.bookings_tab.set_bookings_data(self.bookings_data)
    
    def update_tracking_tab_data(self):
        """Update tracking tab with current data"""
        if hasattr(self, 'tracking_tab'):
            self.tracking_tab.set_routes_data(self.routes_data)
            self.tracking_tab.set_buses_data(self.buses_data)
    
    def run(self):
        """Start the application"""
        self.root.mainloop()