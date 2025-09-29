"""
Seat selection component
"""

import tkinter as tk
from tkinter import messagebox
from typing import List, Callable

class SeatSelector:
    def __init__(self, parent, bus_capacity: int, booked_seats: List[int], callback: Callable):
        self.parent = parent
        self.bus_capacity = bus_capacity
        self.booked_seats = booked_seats
        self.callback = callback
        self.selected_seats = []
        
        self.window = tk.Toplevel(parent)
        self.window.title("Select Seats")
        self.window.geometry("600x500")
        self.window.transient(parent)
        self.window.grab_set()
        
        self.create_seat_layout()
    
    def create_seat_layout(self):
        # Title
        title_label = tk.Label(self.window, text="Select Your Seats", 
                              font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Legend
        legend_frame = tk.Frame(self.window)
        legend_frame.pack(pady=5)
        
        tk.Label(legend_frame, text="Legend:", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
        
        available_btn = tk.Button(legend_frame, text="Available", bg="lightgreen", 
                                 state="disabled", width=8)
        available_btn.pack(side=tk.LEFT, padx=5)
        
        selected_btn = tk.Button(legend_frame, text="Selected", bg="yellow", 
                                state="disabled", width=8)
        selected_btn.pack(side=tk.LEFT, padx=5)
        
        booked_btn = tk.Button(legend_frame, text="Booked", bg="red", 
                              state="disabled", width=8)
        booked_btn.pack(side=tk.LEFT, padx=5)
        
        # Seat layout
        seat_frame = tk.Frame(self.window)
        seat_frame.pack(pady=20, expand=True, fill=tk.BOTH)
        
        # Create seats in a bus-like layout (2-2 configuration)
        rows = (self.bus_capacity + 3) // 4  # 4 seats per row
        self.seat_buttons = {}
        
        for row in range(rows):
            row_frame = tk.Frame(seat_frame)
            row_frame.pack(pady=2)
            
            # Left side seats
            for col in range(2):
                seat_num = row * 4 + col + 1
                if seat_num <= self.bus_capacity:
                    btn = tk.Button(row_frame, text=str(seat_num), width=4, height=2,
                                   command=lambda s=seat_num: self.toggle_seat(s))
                    btn.pack(side=tk.LEFT, padx=2)
                    self.seat_buttons[seat_num] = btn
                    self.update_seat_color(seat_num)
            
            # Aisle space
            tk.Label(row_frame, text="  ", width=3).pack(side=tk.LEFT)
            
            # Right side seats
            for col in range(2, 4):
                seat_num = row * 4 + col + 1
                if seat_num <= self.bus_capacity:
                    btn = tk.Button(row_frame, text=str(seat_num), width=4, height=2,
                                   command=lambda s=seat_num: self.toggle_seat(s))
                    btn.pack(side=tk.LEFT, padx=2)
                    self.seat_buttons[seat_num] = btn
                    self.update_seat_color(seat_num)
        
        # Selected seats info
        self.info_label = tk.Label(self.window, text="Selected seats: None", 
                                  font=("Arial", 10))
        self.info_label.pack(pady=10)
        
        # Buttons
        button_frame = tk.Frame(self.window)
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="Confirm Selection", bg="green", fg="white",
                 command=self.confirm_selection).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Cancel", command=self.window.destroy).pack(side=tk.LEFT, padx=5)
    
    def update_seat_color(self, seat_num):
        btn = self.seat_buttons[seat_num]
        if seat_num in self.booked_seats:
            btn.config(bg="red", state="disabled")
        elif seat_num in self.selected_seats:
            btn.config(bg="yellow", state="normal")
        else:
            btn.config(bg="lightgreen", state="normal")
    
    def toggle_seat(self, seat_num):
        if seat_num in self.booked_seats:
            return
        
        if seat_num in self.selected_seats:
            self.selected_seats.remove(seat_num)
        else:
            self.selected_seats.append(seat_num)
        
        self.update_seat_color(seat_num)
        self.update_info_label()
    
    def update_info_label(self):
        if self.selected_seats:
            seats_text = ", ".join(map(str, sorted(self.selected_seats)))
            self.info_label.config(text=f"Selected seats: {seats_text}")
        else:
            self.info_label.config(text="Selected seats: None")
    
    def confirm_selection(self):
        if not self.selected_seats:
            messagebox.showwarning("No Selection", "Please select at least one seat.")
            return
        
        self.callback(self.selected_seats)
        self.window.destroy()