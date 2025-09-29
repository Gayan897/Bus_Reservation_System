"""
Database management for the Bus Reservation System
"""

import sqlite3
import json
import random
from typing import List
from .models import Route, Bus, Staff

class DatabaseManager:
    def __init__(self, db_name="bus_reservation.db"):
        self.db_name = db_name
        self.init_database()
    
    def init_database(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Routes table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS routes (
                route_id TEXT PRIMARY KEY,
                origin TEXT,
                destination TEXT,
                distance REAL,
                duration INTEGER,
                stops TEXT,
                fare REAL
            )
        ''')
        
        # Buses table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS buses (
                bus_id TEXT PRIMARY KEY,
                bus_number TEXT UNIQUE,
                capacity INTEGER,
                bus_type TEXT,
                driver_id TEXT,
                conductor_id TEXT,
                status TEXT
            )
        ''')
        
        # Staff table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS staff (
                staff_id TEXT PRIMARY KEY,
                name TEXT,
                role TEXT,
                license_number TEXT,
                phone TEXT,
                salary REAL
            )
        ''')
        
        # Bookings table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS bookings (
                booking_id TEXT PRIMARY KEY,
                passenger_name TEXT,
                phone TEXT,
                email TEXT,
                route_id TEXT,
                bus_id TEXT,
                seat_numbers TEXT,
                booking_date TEXT,
                journey_date TEXT,
                total_fare REAL,
                payment_status TEXT,
                booking_status TEXT
            )
        ''')
        
        # Seat bookings table for tracking occupied seats
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS seat_bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                bus_id TEXT,
                journey_date TEXT,
                seat_number INTEGER,
                booking_id TEXT,
                UNIQUE(bus_id, journey_date, seat_number)
            )
        ''')
        
        conn.commit()
        conn.close()
        
        # Insert sample data if tables are empty
        self.insert_sample_data()
    
    def insert_sample_data(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Check if data already exists
        cursor.execute("SELECT COUNT(*) FROM routes")
        if cursor.fetchone()[0] > 0:
            conn.close()
            return
        
        # Sri Lankan bus routes
        sample_routes = [
            Route("R001", "Colombo", "Kandy", 115.0, 180, ["Kadawatha", "Meerigama", "Pasyala", "Kegalle"], 450.0),
            Route("R002", "Colombo", "Galle", 119.0, 150, ["Panadura", "Kalutara", "Bentota", "Ambalangoda"], 380.0),
            Route("R003", "Colombo", "Anuradhapura", 205.0, 240, ["Gampaha", "Kurunegala", "Dambulla"], 520.0),
            Route("R004", "Kandy", "Nuwara Eliya", 78.0, 120, ["Peradeniya", "Gampola", "Nawalapitiya", "Hatton"], 350.0),
            Route("R005", "Colombo", "Jaffna", 396.0, 420, ["Kurunegala", "Anuradhapura", "Vavuniya", "Kilinochchi"], 950.0),
            Route("R006", "Kandy", "Batticaloa", 159.0, 210, ["Mahiyangana", "Ampara", "Kalmunai"], 480.0),
            Route("R007", "Colombo", "Matara", 160.0, 180, ["Panadura", "Kalutara", "Galle", "Weligama"], 420.0),
            Route("R008", "Negombo", "Kandy", 89.0, 150, ["Gampaha", "Meerigama", "Kegalle"], 380.0),
            Route("R009", "Colombo", "Trincomalee", 257.0, 300, ["Kurunegala", "Dambulla", "Habarana"], 650.0),
            Route("R010", "Galle", "Hambantota", 97.0, 120, ["Matara", "Tangalle", "Tissamaharama"], 320.0),
        ]
        
        for route in sample_routes:
            cursor.execute('''
                INSERT INTO routes VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (route.route_id, route.origin, route.destination, route.distance,
                  route.duration, json.dumps(route.stops), route.fare))
        
        # Sri Lankan buses with local naming
        sample_buses = [
            Bus("B001", "NC-7854", 40, "Air Conditioned", "D001", "C001"),
            Bus("B002", "WP-CAB-5632", 45, "Semi-Luxury", "D002", "C002"),
            Bus("B003", "CP-KB-8901", 50, "Normal", "D003", "C003"),
            Bus("B004", "SP-GM-4567", 35, "Air Conditioned", "D004", "C004"),
            Bus("B005", "NW-KG-3421", 42, "Semi-Luxury", "D005", "C005"),
            Bus("B006", "UP-BD-7890", 38, "Luxury", "D006", "C006"),
            Bus("B007", "SG-MR-2345", 48, "Normal", "D007", "C007"),
            Bus("B008", "NP-JA-9876", 40, "Air Conditioned", "D008", "C008"),
        ]
        
        for bus in sample_buses:
            cursor.execute('''
                INSERT INTO buses VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (bus.bus_id, bus.bus_number, bus.capacity, bus.bus_type,
                  bus.driver_id, bus.conductor_id, bus.status))
        
        # Sri Lankan staff with local names
        sample_staff = [
            Staff("D001", "Sunil Perera", "Driver", "DL-123456", "077-1234567", 85000.0),
            Staff("D002", "Kamal Silva", "Driver", "DL-234567", "071-2345678", 88000.0),
            Staff("D003", "Nimal Fernando", "Driver", "DL-345678", "076-3456789", 82000.0),
            Staff("D004", "Ranjith Jayawardene", "Driver", "DL-456789", "078-4567890", 90000.0),
            Staff("D005", "Bandula Rathnayake", "Driver", "DL-567890", "077-5678901", 86000.0),
            Staff("D006", "Chaminda Wickramasinghe", "Driver", "DL-678901", "071-6789012", 92000.0),
            Staff("D007", "Ajith Mendis", "Driver", "DL-789012", "076-7890123", 84000.0),
            Staff("D008", "Prasad Gunasekera", "Driver", "DL-890123", "078-8901234", 87000.0),
            Staff("C001", "Mala Siriwardena", "Conductor", None, "077-1111111", 55000.0),
            Staff("C002", "Kamani Wijesekera", "Conductor", None, "071-2222222", 58000.0),
            Staff("C003", "Sandya Peiris", "Conductor", None, "076-3333333", 52000.0),
            Staff("C004", "Priyanka Rajapaksa", "Conductor", None, "078-4444444", 60000.0),
            Staff("C005", "Nilmini Kumarasinghe", "Conductor", None, "077-5555555", 56000.0),
            Staff("C006", "Shanti Amarasekera", "Conductor", None, "071-6666666", 62000.0),
            Staff("C007", "Champa Jayasuriya", "Conductor", None, "076-7777777", 54000.0),
            Staff("C008", "Malka de Silva", "Conductor", None, "078-8888888", 59000.0),
        ]
        
        for staff in sample_staff:
            cursor.execute('''
                INSERT INTO staff VALUES (?, ?, ?, ?, ?, ?)
            ''', (staff.staff_id, staff.name, staff.role, staff.license_number,
                  staff.phone, staff.salary))
        
        conn.commit()
        conn.close()
    
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_name)