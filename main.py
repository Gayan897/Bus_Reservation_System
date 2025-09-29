#!/usr/bin/env python3
"""
Main entry point for the Bus Reservation System
"""

import tkinter as tk
from tkinter import messagebox
from gui.main_window import BusReservationSystem

def main():
    """Main function to run the Bus Reservation System"""
    try:
        app = BusReservationSystem()
        app.run()
    except Exception as e:
        print(f"Error starting application: {e}")
        messagebox.showerror("Startup Error", f"Failed to start application: {e}")

if __name__ == "__main__":
    main()