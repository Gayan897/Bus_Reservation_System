"""
Bookings management tab
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json

class BookingsTab:
    def __init__(self, parent, db, load_bookings_callback):
        self.parent = parent
        self.db = db
        self.load_bookings_callback = load_bookings_callback
        self.bookings_data = []
        
        self.create_widgets()
    
    def create_widgets(self):
        # Search frame
        search_frame = tk.Frame(self.parent)
        search_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(search_frame, text="Search:").pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side=tk.LEFT, padx=5)
        search_entry.bind('<KeyRelease>', self.search_bookings)
        
        tk.Button(search_frame, text="Generate Ticket", bg="blue", fg="white",
                 command=self.generate_ticket).pack(side=tk.RIGHT, padx=5)
        tk.Button(search_frame, text="Cancel Booking", bg="red", fg="white",
                 command=self.cancel_booking).pack(side=tk.RIGHT, padx=5)
        
        # Bookings treeview
        columns = ("Booking ID", "Passenger", "Phone", "Route", "Seats", "Date", "Fare", "Status")
        self.bookings_tree = ttk.Treeview(self.parent, columns=columns, show="headings", height=20)
        
        for col in columns:
            self.bookings_tree.heading(col, text=col)
            self.bookings_tree.column(col, width=120)
        
        bookings_scrollbar = ttk.Scrollbar(self.parent, orient=tk.VERTICAL, command=self.bookings_tree.yview)
        self.bookings_tree.configure(yscrollcommand=bookings_scrollbar.set)
        
        self.bookings_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        bookings_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def set_bookings_data(self, bookings_data):
        """Set bookings data and populate treeview"""
        self.bookings_data = bookings_data
        
        # Clear and populate bookings treeview
        for item in self.bookings_tree.get_children():
            self.bookings_tree.delete(item)
        
        for booking in bookings_data:
            route_info = f"{booking[12]} → {booking[13]}"  # origin → destination
            self.bookings_tree.insert("", "end", values=(
                booking[0], booking[1], booking[2], route_info, booking[6], 
                booking[8], f"Rs. {booking[9]:.2f}", booking[11]
            ))
    
    def search_bookings(self, event=None):
        """Search bookings based on search term"""
        search_term = self.search_var.get().lower()
        
        # Clear current items
        for item in self.bookings_tree.get_children():
            self.bookings_tree.delete(item)
        
        # Filter and display matching bookings
        for booking in self.bookings_data:
            if (search_term in booking[0].lower() or  # booking_id
                search_term in booking[1].lower() or  # passenger_name
                search_term in booking[2].lower()):   # phone
                
                route_info = f"{booking[12]} → {booking[13]}"  # origin → destination
                self.bookings_tree.insert("", "end", values=(
                    booking[0], booking[1], booking[2], route_info, booking[6], 
                    booking[8], f"Rs. {booking[9]:.2f}", booking[11]
                ))
    
    def generate_ticket(self):
        """Generate mobile ticket for selected booking"""
        selected = self.bookings_tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a booking to generate ticket.")
            return
        
        # Get booking details
        booking_values = self.bookings_tree.item(selected[0])['values']
        booking_id = booking_values[0]
        
        # Find full booking data
        booking_data = None
        for booking in self.bookings_data:
            if booking[0] == booking_id:
                booking_data = booking
                break
        
        if not booking_data:
            messagebox.showerror("Error", "Booking data not found.")
            return
        
        # Create ticket window
        ticket_window = tk.Toplevel(self.parent)
        ticket_window.title(f"Mobile Ticket - {booking_id}")
        ticket_window.geometry("400x600")
        ticket_window.configure(bg="white")
        
        # Ticket content
        ticket_content = f"""
        🚌 LANKA BUS TICKET
        ═══════════════════════════
        
        BOOKING ID: {booking_data[0]}
        
        PASSENGER DETAILS:
        Name: {booking_data[1]}
        Phone: {booking_data[2]}
        Email: {booking_data[3]}
        
        JOURNEY DETAILS:
        From: {booking_data[12]}
        To: {booking_data[13]}
        Date: {booking_data[8]}
        Departure: 08:00 AM
        
        BUS DETAILS:
        Bus Number: {booking_data[5]}
        Seats: {booking_data[6]}
        
        PAYMENT:
        Total Fare: Rs. {booking_data[9]:.2f}
        Status: {booking_data[10]}
        
        BOOKING STATUS: {booking_data[11]}
        Booked on: {booking_data[7]}
        
        ═══════════════════════════
        කරුණාකර මෙම ටිකට්පත කොන්දොස්තරට පෙන්වන්න
        Please show this ticket to the conductor
        
        QR Code: LK-{booking_data[0]}-{hash(booking_data[0]) % 10000}
        """
        
        tk.Label(ticket_window, text=ticket_content, font=("Courier", 10), 
                justify=tk.LEFT, bg="white").pack(padx=20, pady=20)
        
        tk.Button(ticket_window, text="Print Ticket", bg="blue", fg="white",
                 command=lambda: messagebox.showinfo("Print", "Ticket sent to printer!")).pack(pady=10)
    
    def cancel_booking(self):
        """Cancel selected booking"""
        selected = self.bookings_tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a booking to cancel.")
            return
        
        booking_values = self.bookings_tree.item(selected[0])['values']
        booking_id = booking_values[0]
        
        # Confirm cancellation
        if messagebox.askyesno("Confirm Cancellation", 
                              f"Are you sure you want to cancel booking {booking_id}?"):
            
            conn = self.db.get_connection()
            cursor = conn.cursor()
            
            # Update booking status
            cursor.execute("""
                UPDATE bookings SET booking_status = 'Cancelled' 
                WHERE booking_id = ?
            """, (booking_id,))
            
            # Remove seat bookings
            cursor.execute("""
                DELETE FROM seat_bookings WHERE booking_id = ?
            """, (booking_id,))
            
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Cancelled", f"Booking {booking_id} has been cancelled.")
            self.load_bookings_callback()