<div align="center">

# 🚌 Bus Reservation System

### A Modern Desktop Application for Bus Ticket Booking & Management



---

## 🌟 Overview

A comprehensive, feature-rich bus reservation system designed for the Sri Lankan transport context. Built with Python and Tkinter, this application provides an intuitive interface for managing bookings, routes, fleet operations, and real-time bus tracking.

<div align="center">

### ⚡ Key Highlights

| Feature | Description |
|---------|-------------|
| 🎫 **Smart Booking** | Interactive seat selection with real-time availability |
| 📍 **Live Tracking** | Real-time bus location and ETA updates |
| 💳 **Payment Gateway** | Integrated payment processing simulation |
| 🎟️ **Digital Tickets** | QR-enabled mobile tickets with bilingual support |
| 📊 **Fleet Management** | Complete bus inventory and staff management |

</div>

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 🎫 Booking Management
- ✅ Interactive visual seat map (2-2 configuration)
- ✅ Real-time seat availability checking
- ✅ Multi-passenger booking support
- ✅ Booking history and search
- ✅ Easy cancellation process
- ✅ Journey date & time selection

</td>
<td width="50%">

### 🗺️ Route Management
- ✅ Pre-configured Sri Lankan routes
- ✅ Distance & duration tracking
- ✅ Multi-stop route support
- ✅ Dynamic fare calculation
- ✅ CRUD operations for routes
- ✅ Major city coverage

</td>
</tr>
<tr>
<td width="50%">

### 🚍 Fleet Management
- ✅ Bus inventory tracking
- ✅ Multiple bus types (AC/Semi-Luxury/Normal)
- ✅ 35-50 seat capacity range
- ✅ Status monitoring (Available/In Transit)
- ✅ Driver & conductor assignment
- ✅ Sri Lankan registration format

</td>
<td width="50%">

### 👥 Staff Management
- ✅ Driver & conductor database
- ✅ License tracking
- ✅ Contact management
- ✅ Salary records
- ✅ Assignment tracking
- ✅ Performance monitoring ready

</td>
</tr>
<tr>
<td width="50%">

### 📍 Real-Time Tracking
- ✅ Live location updates
- ✅ Visual progress bars
- ✅ ETA calculations
- ✅ Route progress monitoring
- ✅ Demo simulation mode
- ✅ Background updates

</td>
<td width="50%">

### 💳 Payment & Tickets
- ✅ Payment processing simulation
- ✅ Transaction ID generation
- ✅ Digital mobile tickets
- ✅ QR code integration
- ✅ Bilingual support (EN/SI)
- ✅ Print-ready format

</td>
</tr>
</table>

---

## 📸 Screenshots

<div align="center">

### 🎫 New Booking Interface
![Booking Interface](<img width="1193" height="826" alt="image" src="https://github.com/user-attachments/assets/92f30f41-c16c-4218-8ace-946e3c24c134" />
)
*Streamlined booking form with passenger details, route selection, and integrated seat booking*

---

### 🪑 Interactive Seat Selection
![Seat Selection](<img width="811" height="894" alt="image" src="https://github.com/user-attachments/assets/5996de87-420b-4d5b-9f3e-ce82efb6b1f2" />
)
*Visual seat map with color-coded availability - Green (Available), Yellow (Selected), Red (Booked)*

---

### 🗺️ Routes Management
![Routes Management](<img width="1402" height="821" alt="image" src="https://github.com/user-attachments/assets/92e39c3d-a28c-4fd4-9a2b-f749e2a62194" />
)
*Comprehensive route management with distance, duration, and fare information*

---

### 🚍 Bus Fleet Overview
![Bus Fleet](<img width="1401" height="823" alt="image" src="https://github.com/user-attachments/assets/a2471fe1-b21a-4b4f-86aa-2026f76e4b0c" />
)
*Complete fleet inventory with real-time status and staff assignments*

---

### 👥 Staff Management
![Staff Management](<img width="1397" height="815" alt="image" src="https://github.com/user-attachments/assets/17499b63-f0e9-419c-a134-6e6340d12540" />
)
*Driver and conductor database with license, contact, and salary tracking*

---

### 📊 Bookings Dashboard
![Bookings Dashboard](screenshots/bookings_dashboard.png)
*Search, filter, and manage all bookings with advanced filtering options*

---

### 📍 Real-Time Bus Tracking
![Bus Tracking](<img width="1396" height="817" alt="image" src="https://github.com/user-attachments/assets/414ba5eb-f314-4921-a2f1-11613b43373f" />
)
*Live tracking interface with progress visualization and ETA information*

---

### 🎟️ Digital Mobile Ticket
![Mobile Ticket](<img width="1400" height="815" alt="image" src="https://github.com/user-attachments/assets/fe5a2a80-2cf9-437d-869f-f7a56619e709" />
)
*QR-enabled digital ticket with complete journey details in English and Sinhala*

</div>

---

## 🛠️ Technology Stack

<div align="center">

| Category | Technology |
|----------|-----------|
| **Language** | Python 3.7+ |
| **GUI Framework** | Tkinter (ttk) |
| **Database** | SQLite3 |
| **Data Format** | JSON |
| **Concurrency** | Threading |
| **Architecture** | MVC Pattern |

</div>

---

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.7+** - [Download here](https://www.python.org/downloads/)
- **Tkinter** (usually bundled with Python)
- **SQLite3** (included with Python)

---

## 🚀 Installation

### Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/bus-reservation-system.git

# 2. Navigate to project directory
cd bus-reservation-system

# 3. Verify Python installation
python --version

# 4. Run the application
python bus_reservation.py
```

### Alternative Method

```bash
# Download as ZIP
wget https://github.com/yourusername/bus-reservation-system/archive/main.zip

# Extract
unzip main.zip

# Navigate and run
cd bus-reservation-system-main
python bus_reservation.py
```

---

## 📁 Project Structure

```
bus-reservation-system/
│
├── 📄 bus_reservation.py          # Main application file
├── 💾 bus_reservation.db          # SQLite database (auto-generated)
├── 📖 README.md                   # Documentation
├── 📜 LICENSE                     # MIT License
│
└── 📷 screenshots/                # Application screenshots
    ├── main_dashboard.png
    ├── booking_interface.png
    ├── seat_selection.png
    ├── routes_management.png
    ├── bus_fleet.png
    ├── staff_management.png
    ├── bookings_dashboard.png
    ├── bus_tracking.png
    └── mobile_ticket.png
```

---

## 💾 Database Schema

<details>
<summary><b>Click to expand database structure</b></summary>

### 📊 Tables Overview

#### Routes Table
```sql
route_id      TEXT PRIMARY KEY
origin        TEXT
destination   TEXT
distance      REAL
duration      INTEGER
stops         TEXT (JSON)
fare          REAL
```

#### Buses Table
```sql
bus_id        TEXT PRIMARY KEY
bus_number    TEXT UNIQUE
capacity      INTEGER
bus_type      TEXT
driver_id     TEXT
conductor_id  TEXT
status        TEXT
```

#### Staff Table
```sql
staff_id        TEXT PRIMARY KEY
name            TEXT
role            TEXT
license_number  TEXT
phone           TEXT
salary          REAL
```

#### Bookings Table
```sql
booking_id      TEXT PRIMARY KEY
passenger_name  TEXT
phone           TEXT
email           TEXT
route_id        TEXT
bus_id          TEXT
seat_numbers    TEXT (JSON)
booking_date    TEXT
journey_date    TEXT
total_fare      REAL
payment_status  TEXT
booking_status  TEXT
```

#### Seat Bookings Table
```sql
id            INTEGER PRIMARY KEY AUTOINCREMENT
bus_id        TEXT
journey_date  TEXT
seat_number   INTEGER
booking_id    TEXT
UNIQUE(bus_id, journey_date, seat_number)
```

</details>

---

## 📖 Usage

### 🎫 Making a New Booking

1. Navigate to **"New Booking"** tab
2. Fill in passenger information:
   - Full name
   - Contact phone number
   - Email address
3. Select your journey:
   - Choose route from dropdown
   - Pick journey date
   - Select departure time
4. Choose an available bus
5. Click **"Select Seats"** button
6. Pick your preferred seats from the visual map
7. Review total fare
8. Click **"Book Now"** to process payment

### 🗺️ Managing Routes

- **View Routes**: Click on "Routes" tab to see all available routes
- **Add New Route**: Click "Add Route" button and fill in details
- **Edit Route**: Select a route and click "Edit Route"
- **Delete Route**: Select a route and click "Delete Route"

### 📍 Tracking Buses

1. Go to **"Bus Tracking"** tab
2. Click **"Start Demo Trip"** to simulate a journey
3. Watch real-time progress updates
4. View current location and ETA
5. Click **"Refresh Tracking"** for manual updates

### 📊 Managing Bookings

- **Search**: Use the search bar to find bookings by ID, name, or phone
- **Generate Ticket**: Select booking → Click "Generate Ticket"
- **Cancel Booking**: Select booking → Click "Cancel Booking"

---

## 🎯 Sample Data

The system includes pre-loaded data for immediate testing:

<div align="center">

| Category | Count | Details |
|----------|-------|---------|
| 🗺️ **Routes** | 10 | Major Sri Lankan cities |
| 🚍 **Buses** | 8 | Various types & capacities |
| 👥 **Staff** | 16 | 8 drivers + 8 conductors |

### Featured Routes

- Colombo ↔ Kandy (115 km, Rs. 450)
- Colombo ↔ Galle (119 km, Rs. 380)
- Colombo ↔ Jaffna (396 km, Rs. 950)
- Kandy ↔ Nuwara Eliya (78 km, Rs. 350)
- *...and 6 more routes*

</div>

---

## ⚙️ Customization

### Adding Routes

Routes can be added via UI or programmatically in `DatabaseManager.insert_sample_data()`:

```python
Route("R011", "Colombo", "Trincomalee", 257.0, 300, 
      ["Kurunegala", "Dambulla"], 650.0)
```

### Modifying Fare Structure

Current formula: `Total Fare = Number of Seats × Route Fare`

Adjust route fares in the database or implement dynamic pricing based on:
- Time of day
- Bus type
- Peak/off-peak seasons

### Bus Types

Available categories:
- Air Conditioned (AC)
- Semi-Luxury
- Normal
- Luxury

---

## ⚠️ Known Limitations

- Payment gateway is simulated (not production-ready)
- Bus tracking uses simulation (no actual GPS integration)
- Single-user desktop application (no concurrent access)
- No user authentication system
- Limited to local database (no cloud sync)

---

## 🔮 Future Enhancements

<div align="center">

### Development Roadmap

</div>

- [ ] 💳 Real payment gateway integration (Stripe/PayPal)
- [ ] 📱 SMS & Email notification system
- [ ] 🌐 Multi-language support (Tamil, English, Sinhala)
- [ ] 👤 User authentication & role-based access
- [ ] 🌍 Web-based interface (Django/Flask)
- [ ] 📱 Mobile app (React Native/Flutter)
- [ ] 🛰️ Real GPS tracking integration
- [ ] 📊 Advanced analytics & reporting
- [ ] 🎟️ Discount codes & promotions
- [ ] ⭐ Customer loyalty program
- [ ] 🔔 Push notifications
- [ ] 📧 Automated email receipts
- [ ] 💬 Customer support chat
- [ ] 🌙 Dark mode support

---

