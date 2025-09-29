"""
Booking tab component
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import json
import random
from typing import List

from database.models import Booking
from services.payment_processor import PaymentProcessor

# Import SeatSelector directly without circular dependency
try:
    from .seat_selector import SeatSelector
except ImportError:
    # Fallback for direct execution
    from gui.components.seat_selector import SeatSelector

class BookingTab:
    def __init__(self, parent, db, load_bookings_callback):
        self.parent = parent
        self.db = db
        self.load_bookings_callback = load_bookings_callback
        self.selected_seats = []
        self.available_buses = []
        self.routes_data = []
        
        self.create_widgets()
    
    def create_widgets(self):
        # Passenger details frame
        passenger_frame = ttk.LabelFrame(self.parent, text="Passenger Details", padding=10)
        passenger_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(passenger_frame, text="Name:").grid(row=0, column=0, sticky=tk.W)
        self.passenger_name = tk.Entry(passenger_frame, width=30)
        self.passenger_name.grid(row=0, column=1, padx=5)
        
        tk.Label(passenger_frame, text="Phone:").grid(row=0, column=2, sticky=tk.W)
        self.passenger_phone = tk.Entry(passenger_frame, width=20)
        self.passenger_phone.grid(row=0, column=3, padx=5)
        
        tk.Label(passenger_frame, text="Email:").grid(row=1, column=0, sticky=tk.W)
        self.passenger_email = tk.Entry(passenger_frame, width=30)
        self.passenger_email.grid(row=1, column=1, padx=5)
        
        # Journey details frame
        journey_frame = ttk.LabelFrame(self.parent, text="Journey Details", padding=10)
        journey_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(journey_frame, text="Route:").grid(row=0, column=0, sticky=tk.W)
        self.route_var = tk.StringVar()
        self.route_combo = ttk.Combobox(journey_frame, textvariable=self.route_var, width=40)
        self.route_combo.grid(row=0, column=1, padx=5)
        self.route_combo.bind('<<ComboboxSelected>>', self.on_route_selected)
        
        tk.Label(journey_frame, text="Journey Date:").grid(row=0, column=2, sticky=tk.W)
        self.journey_date = tk.Entry(journey_frame, width=15)
        self.journey_date.grid(row=0, column=3, padx=5)
        self.journey_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        # Add time selection for Sri Lankan context
        tk.Label(journey_frame, text="Departure Time:").grid(row=0, column=4, sticky=tk.W)
        self.departure_time = ttk.Combobox(journey_frame, width=12)
        self.departure_time['values'] = ['05:00', '06:30', '08:00', '10:00', '12:00', '14:00', '16:00', '18:00', '20:00']
        self.departure_time.set('08:00')
        self.departure_time.grid(row=0, column=5, padx=5)
        
        tk.Label(journey_frame, text="Bus:").grid(row=1, column=0, sticky=tk.W)
        self.bus_var = tk.StringVar()
        self.bus_combo = ttk.Combobox(journey_frame, textvariable=self.bus_var, width=40)
        self.bus_combo.grid(row=1, column=1, padx=5)
        
        # Seat selection
        seat_frame = ttk.LabelFrame(self.parent, text="Seat Selection", padding=10)
        seat_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.selected_seats_var = tk.StringVar(value="No seats selected")
        tk.Label(seat_frame, textvariable=self.selected_seats_var).pack(side=tk.LEFT)
        
        tk.Button(seat_frame, text="Select Seats", bg="blue", fg="white",
                 command=self.open_seat_selector).pack(side=tk.RIGHT)
        
        # Payment frame
        payment_frame = ttk.LabelFrame(self.parent, text="Payment", padding=10)
        payment_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.total_fare_var = tk.StringVar(value="Total Fare: Rs. 0.00")
        tk.Label(payment_frame, textvariable=self.total_fare_var, font=("Arial", 12, "bold")).pack(side=tk.LEFT)
        
        tk.Button(payment_frame, text="Book Now", bg="green", fg="white", font=("Arial", 12, "bold"),
                 command=self.process_booking).pack(side=tk.RIGHT, padx=10)
    
    def set_routes_data(self, routes_data):
        """Set routes data and populate combo box"""
        self.routes_data = routes_data
        route_options = [f"{r[1]} → {r[2]} (Rs. {r[6]:.2f})" for r in routes_data]
        self.route_combo['values'] = route_options
    
    def set_buses_data(self, buses_data):
        """Set buses data"""
        self.buses_data = buses_data
    
    def on_route_selected(self, event=None):
        """Handle route selection and populate available buses"""
        if not self.route_var.get():
            return
        
        selected_index = self.route_combo.current()
        if selected_index >= 0:
            route = self.routes_data[selected_index]
            # Filter buses that are available for this route
            self.available_buses = [bus for bus in self.buses_data if bus[6] == "Available"]
            
            bus_options = []
            for bus in self.available_buses:
                driver_name = bus[7] if bus[7] else "No Driver"
                bus_options.append(f"{bus[1]} - {bus[3]} ({bus[2]} seats) - Driver: {driver_name}")
            
            self.bus_combo['values'] = bus_options
            
            # Update fare calculation
            if self.selected_seats:
                total_fare = len(self.selected_seats) * route[6]
                self.total_fare_var.set(f"Total Fare: Rs. {total_fare:.2f}")
    
    def open_seat_selector(self):
        """Open seat selection dialog"""
        if not self.bus_var.get():
            messagebox.showwarning("No Bus Selected", "Please select a bus first.")
            return
        
        bus_index = self.bus_combo.current()
        if bus_index < 0:
            return
        
        selected_bus = self.available_buses[bus_index]
        bus_capacity = selected_bus[2]
        
        # Get already booked seats for this bus and date
        journey_date = self.journey_date.get()
        booked_seats = self.get_booked_seats(selected_bus[0], journey_date)
        
        def on_seats_selected(seats):
            self.selected_seats = seats
            seats_text = ", ".join(map(str, sorted(seats)))
            self.selected_seats_var.set(f"Selected seats: {seats_text}")
            
            # Update total fare
            if self.route_var.get():
                route_index = self.route_combo.current()
                route_fare = self.routes_data[route_index][6]
                total_fare = len(seats) * route_fare
                self.total_fare_var.set(f"Total Fare: Rs. {total_fare:.2f}")
        
        SeatSelector(self.parent, bus_capacity, booked_seats, on_seats_selected)
    
    def get_booked_seats(self, bus_id: str, journey_date: str) -> List[int]:
        """Get list of booked seats for a specific bus and date"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT seat_number FROM seat_bookings 
            WHERE bus_id = ? AND journey_date = ?
        """, (bus_id, journey_date))
        booked_seats = [row[0] for row in cursor.fetchall()]
        conn.close()
        return booked_seats
    
    def process_booking(self):
        """Process the booking with payment"""
        # Validate input
        if not all([self.passenger_name.get(), self.passenger_phone.get(), 
                   self.passenger_email.get(), self.route_var.get(), 
                   self.bus_var.get(), self.selected_seats]):
            messagebox.showerror("Incomplete Information", 
                               "Please fill all fields and select seats.")
            return
        
        try:
            # Get booking details
            route_index = self.route_combo.current()
            bus_index = self.bus_combo.current()
            route = self.routes_data[route_index]
            bus = self.available_buses[bus_index]
            
            total_fare = len(self.selected_seats) * route[6]
            
            # Process payment
            payment_result = PaymentProcessor.process_payment(
                total_fare, "Credit Card", {"card_number": "**** **** **** 1234"}
            )
            
            if payment_result['status'] == 'success':
                # Create booking
                booking_id = f"BK{random.randint(1000, 9999)}"
                booking = Booking(
                    booking_id=booking_id,
                    passenger_name=self.passenger_name.get(),
                    phone=self.passenger_phone.get(),
                    email=self.passenger_email.get(),
                    route_id=route[0],
                    bus_id=bus[0],
                    seat_numbers=self.selected_seats,
                    booking_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    journey_date=self.journey_date.get(),
                    total_fare=total_fare,
                    payment_status="Paid",
                    booking_status="Active"
                )
                
                # Save to database
                self.save_booking(booking)
                
                # Show success message
                messagebox.showinfo("Booking Confirmed", 
                                  f"Booking confirmed!\nBooking ID: {booking_id}\n"
                                  f"Transaction ID: {payment_result['transaction_id']}")
                
                # Clear form and reload data
                self.clear_booking_form()
                self.load_bookings_callback()
                
            else:
                messagebox.showerror("Payment Failed", 
                                   f"Payment failed: {payment_result.get('error', 'Unknown error')}")
                
        except Exception as e:
            messagebox.showerror("Booking Error", f"An error occurred while processing booking: {str(e)}")
            print(f"Booking error details: {e}")  # For debugging
    
    def save_booking(self, booking: Booking):
        """Save booking to database"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Insert booking
        cursor.execute('''
            INSERT INTO bookings VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            booking.booking_id, booking.passenger_name, booking.phone, booking.email,
            booking.route_id, booking.bus_id, json.dumps(booking.seat_numbers),
            booking.booking_date, booking.journey_date, booking.total_fare,
            booking.payment_status, booking.booking_status
        ))
        
        # Insert seat bookings
        for seat in booking.seat_numbers:
            cursor.execute('''
                INSERT INTO seat_bookings (bus_id, journey_date, seat_number, booking_id)
                VALUES (?, ?, ?, ?)
            ''', (booking.bus_id, booking.journey_date, seat, booking.booking_id))
        
        conn.commit()
        conn.close()
    
    def clear_booking_form(self):
        """Clear the booking form"""
        self.passenger_name.delete(0, tk.END)
        self.passenger_phone.delete(0, tk.END)
        self.passenger_email.delete(0, tk.END)
        self.route_var.set("")
        self.bus_var.set("")
        self.selected_seats = []
        self.selected_seats_var.set("No seats selected")
        self.total_fare_var.set("Total Fare: Rs. 0.00")