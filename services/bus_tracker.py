"""
Bus tracking service for real-time location updates
"""

from datetime import datetime, timedelta
from typing import Dict, List
from database.models import Route

class BusTracker:
    def __init__(self):
        self.active_trips = {}
        self.tracking_active = False
    
    def start_trip(self, bus_id: str, route: Route):
        """Start tracking a bus trip"""
        self.active_trips[bus_id] = {
            'route': route,
            'start_time': datetime.now(),
            'current_location': route.origin,
            'progress': 0.0,  # 0 to 100 percent
            'estimated_arrival': datetime.now() + timedelta(minutes=route.duration)
        }
    
    def get_bus_location(self, bus_id: str) -> Dict:
        """Get current location and status of a bus"""
        if bus_id not in self.active_trips:
            return {'status': 'Not in transit', 'location': 'Depot'}
        
        trip = self.active_trips[bus_id]
        elapsed = (datetime.now() - trip['start_time']).total_seconds() / 60
        progress = min((elapsed / trip['route'].duration) * 100, 100)
        
        # Simulate location updates
        if progress < 25:
            location = trip['route'].origin
        elif progress < 50:
            location = trip['route'].stops[0] if trip['route'].stops else "En route"
        elif progress < 75:
            location = trip['route'].stops[-1] if trip['route'].stops else "En route"
        else:
            location = trip['route'].destination
        
        trip['progress'] = progress
        trip['current_location'] = location
        
        if progress >= 100:
            del self.active_trips[bus_id]
            return {'status': 'Arrived', 'location': trip['route'].destination, 'progress': 100}
        
        return {
            'status': 'In transit',
            'location': location,
            'progress': progress,
            'eta': trip['estimated_arrival'].strftime("%H:%M")
        }