"""
Data models for the Bus Reservation System
"""

from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class Route:
    route_id: str
    origin: str
    destination: str
    distance: float
    duration: int  # in minutes
    stops: List[str]
    fare: float

@dataclass
class Bus:
    bus_id: str
    bus_number: str
    capacity: int
    bus_type: str
    driver_id: Optional[str] = None
    conductor_id: Optional[str] = None
    status: str = "Available"

@dataclass
class Staff:
    staff_id: str
    name: str
    role: str  # Driver or Conductor
    license_number: Optional[str] = None
    phone: str = ""
    salary: float = 0.0

@dataclass
class Booking:
    booking_id: str
    passenger_name: str
    phone: str
    email: str
    route_id: str
    bus_id: str
    seat_numbers: List[int]
    booking_date: str
    journey_date: str
    total_fare: float
    payment_status: str = "Pending"
    booking_status: str = "Active"