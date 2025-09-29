"""
Booking management service
"""

import json
from typing import List
from database.models import Booking

class BookingManager:
    def __init__(self, db):
        self.db = db
    
    def create_booking(self, booking: Booking) -> bool:
        """Create a new booking"""
        try:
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
            return True
            
        except Exception as e:
            print(f"Error creating booking: {e}")
            return False
    
    def cancel_booking(self, booking_id: str) -> bool:
        """Cancel a booking"""
        try:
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
            return True
            
        except Exception as e:
            print(f"Error cancelling booking: {e}")
            return False
    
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