"""
Constants for the Bus Reservation System
"""

# Bus types
BUS_TYPES = [
    "Air Conditioned",
    "Semi-Luxury", 
    "Luxury",
    "Normal"
]

# Staff roles
STAFF_ROLES = [
    "Driver",
    "Conductor"
]

# Payment statuses
PAYMENT_STATUSES = [
    "Pending",
    "Paid",
    "Failed",
    "Refunded"
]

# Booking statuses
BOOKING_STATUSES = [
    "Active",
    "Cancelled",
    "Completed"
]

# Bus statuses
BUS_STATUSES = [
    "Available",
    "In Service",
    "Maintenance",
    "Out of Service"
]

# Sri Lankan provinces for route origins/destinations
SRI_LANKAN_PROVINCES = [
    "Western", "Central", "Southern", "Northern", "Eastern",
    "North Western", "North Central", "Uva", "Sabaragamuwa"
]

# Major cities in Sri Lanka
SRI_LANKAN_CITIES = [
    "Colombo", "Kandy", "Galle", "Jaffna", "Anuradhapura",
    "Trincomalee", "Matara", "Negombo", "Kurunegala", "Badulla",
    "Ratnapura", "Batticaloa", "Hambantota", "Nuwara Eliya"
]