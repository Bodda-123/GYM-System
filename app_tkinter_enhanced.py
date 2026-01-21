"""
Enhanced Gym Management System - Tkinter Version
A comprehensive desktop application for managing gym operations using Tkinter and SQLite.
Features modern UI/UX design with colors, shapes, and improved visual appeal.
Uses Tkinter which comes built-in with Python.
"""

import sys
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

# Modern Color Scheme
class Colors:
    """Modern color scheme for the application."""
    PRIMARY = "#2E86AB"      # Deep Blue
    SECONDARY = "#A23B72"    # Purple
    ACCENT = "#F18F01"       # Orange
    SUCCESS = "#06FFA5"      # Mint Green
    WARNING = "#FFD166"      # Yellow
    DANGER = "#EF476F"       # Red
    DARK = "#1D3557"         # Dark Blue
    LIGHT = "#F8F9FA"        # Light Gray
    CARD_BG = "#FFFFFF"      # White
    SHADOW = "#E0E0E0"       # Light Gray for borders

class Database:
    """Database class for gym management system."""
    
    def __init__(self, db_path="gym_management.db"):
        """Initialize database connection."""
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.create_tables()
        self.add_sample_data()
    
    def create_tables(self):
        """Create database tables if they don't exist."""
        cursor = self.conn.cursor()
        
        # Users table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'admin'
        )
        ''')
        
        # Customers table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT,
            join_date TEXT DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # Trainers table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS trainers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            specialty TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT,
            hire_date TEXT DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # Packages table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS packages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            duration_months INTEGER NOT NULL,
            price REAL NOT NULL,
            description TEXT
        )
        ''')
        
        # Subscriptions table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS subscriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            package_id INTEGER NOT NULL,
            start_date TEXT NOT NULL,
            end_date TEXT NOT NULL,
            price REAL NOT NULL,
            subscription_type TEXT,
            status TEXT DEFAULT 'active',
            FOREIGN KEY (customer_id) REFERENCES customers (id),
            FOREIGN KEY (package_id) REFERENCES packages (id)
        )
        ''')
        
        # Attendance table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            check_in_time TEXT NOT NULL,
            check_out_time TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers (id)
        )
        ''')
        
        self.conn.commit()
    
    def add_sample_data(self):
        """Add sample data if tables are empty."""
        cursor = self.conn.cursor()
        
        # Add default admin user
        cursor.execute("SELECT COUNT(*) FROM users")
        if cursor.fetchone()[0] == 0:
            cursor.execute(
                "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                ("admin", "admin123", "admin")
            )
        
        # Add sample packages
        cursor.execute("SELECT COUNT(*) FROM packages")
        if cursor.fetchone()[0] == 0:
            packages = [
                ("Basic Monthly", 1, 50.0, "Basic gym access for one month"),
                ("Premium Monthly", 1, 80.0, "Full gym access including group classes"),
                ("Basic Quarterly", 3, 135.0, "Basic gym access for three months (10% discount)"),
                ("Premium Quarterly", 3, 216.0, "Full gym access for three months (10% discount)"),
                ("Basic Yearly", 12, 480.0, "Basic gym access for one year (20% discount)"),
                ("Premium Yearly", 12, 768.0, "Full gym access for one year (20% discount)")
            ]
            cursor.executemany(
                "INSERT INTO packages (name, duration_months, price, description) VALUES (?, ?, ?, ?)",
                packages
            )
        
        # Add sample trainers
        cursor.execute("SELECT COUNT(*) FROM trainers")
        if cursor.fetchone()[0] == 0:
            trainers = [
                ("John Smith", "Weight Training", "555-0101", "john.smith@email.com"),
                ("Sarah Johnson", "Yoga & Pilates", "555-0102", "sarah.johnson@email.com"),
                ("Mike Wilson", "Cardio & Fitness", "555-0103", "mike.wilson@email.com"),
                ("Emily Davis", "Personal Training", "555-0104", "emily.davis@email.com"),
                ("David Brown", "Strength & Conditioning", "555-0105", "david.brown@email.com")
            ]
            cursor.executemany(
                "INSERT INTO trainers (name, specialty, phone, email) VALUES (?, ?, ?, ?)",
                trainers
            )
        
        # Add sample customers
        cursor.execute("SELECT COUNT(*) FROM customers")
        if cursor.fetchone()[0] == 0:
            customers = [
                ("Alice Johnson", "555-0201", "alice.johnson@email.com"),
                ("Bob Smith", "555-0202", "bob.smith@email.com"),
                ("Carol Williams", "555-0203", "carol.williams@email.com"),
                ("David Brown", "555-0204", "david.brown@email.com"),
                ("Emma Davis", "555-0205", "emma.davis@email.com"),
                ("Frank Miller", "555-0206", "frank.miller@email.com"),
                ("Grace Wilson", "555-0207", "grace.wilson@email.com"),
                ("Henry Moore", "555-0208", "henry.moore@email.com"),
                ("Ivy Taylor", "555-0209", "ivy.taylor@email.com"),
                ("Jack Anderson", "555-0210", "jack.anderson@email.com")
            ]
            cursor.executemany(
                "INSERT INTO customers (name, phone, email) VALUES (?, ?, ?)",
                customers
            )
        
        # Add sample subscriptions
        cursor.execute("SELECT COUNT(*) FROM subscriptions")
        if cursor.fetchone()[0] == 0:
            # Get customer and package IDs
            cursor.execute("SELECT id FROM customers")
            customer_ids = [row[0] for row in cursor.fetchall()]
            
            cursor.execute("SELECT id, price FROM packages")
            packages = cursor.fetchall()
            
            subscriptions = []
            for i, customer_id in enumerate(customer_ids[:8]):  # Create subscriptions for first 8 customers
                package_id, price = packages[i % len(packages)]
                start_date = (datetime.now() - timedelta(days=i*10)).strftime("%Y-%m-%d")
                end_date = (datetime.now() + timedelta(days=30-i*10)).strftime("%Y-%m-%d")
                
                subscriptions.append((customer_id, package_id, start_date, end_date, price, "Monthly"))
            
            cursor.executemany(
                "INSERT INTO subscriptions (customer_id, package_id, start_date, end_date, price, subscription_type) VALUES (?, ?, ?, ?, ?, ?)",
                subscriptions
            )
        
        # Add sample attendance records
        cursor.execute("SELECT COUNT(*) FROM attendance")
        if cursor.fetchone()[0] == 0:
            # Get customer IDs
            cursor.execute("SELECT id FROM customers")
            customer_ids = [row[0] for row in cursor.fetchall()]
            
            attendance_records = []
            for i, customer_id in enumerate(customer_ids[:5]):  # Create attendance for first 5 customers
                check_in_time = (datetime.now() - timedelta(hours=i*2)).strftime("%Y-%m-%d %H:%M:%S")
                
                # Some records have check-out times, some don't
                if i % 2 == 0:
                    check_out_time = (datetime.now() - timedelta(hours=i*2-1)).strftime("%Y-%m-%d %H:%M:%S")
                else:
                    check_out_time = None
                
                attendance_records.append((customer_id, check_in_time, check_out_time))
            
            cursor.executemany(
                "INSERT INTO attendance (customer_id, check_in_time, check_out_time) VALUES (?, ?, ?)",
                attendance_records
            )
        
        self.conn.commit()
    
    def authenticate_user(self, username, password):
        """Authenticate user credentials."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
        return cursor.fetchone() is not None
    
    def get_customer_count(self):
        """Get total number of customers."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM customers")
        result = cursor.fetchone()
        return result['count'] if result else 0
    
    def get_expired_subscriptions_count(self):
        """Get number of expired subscriptions."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM subscriptions WHERE end_date < date('now')")
        result = cursor.fetchone()
        return result['count'] if result else 0
    
    def get_new_subscriptions_last_month(self):
        """Get number of new subscriptions in the last 30 days."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT COUNT(*) as count 
            FROM subscriptions 
            WHERE start_date >= date('now', '-30 days')
        """)
        result = cursor.fetchone()
        return result['count'] if result else 0
    
    def get_new_subscriptions_daily_last_month(self):
        """Get daily new subscriptions count for the last 30 days."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT DATE(start_date) as day, COUNT(*) as count
            FROM subscriptions
            WHERE start_date >= date('now', '-30 days')
            GROUP BY DATE(start_date)
            ORDER BY day
        """)
        return cursor.fetchall()
    
    def get_today_attendance_count(self):
        """Get number of attendance records for today."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT COUNT(*) as count 
            FROM attendance 
            WHERE DATE(check_in_time) = date('now')
        """)
        result = cursor.fetchone()
        return result['count'] if result else 0
    
    def get_all_customers(self):
        """Get all customers."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM customers ORDER BY name")
        return cursor.fetchall()
    
    def get_customer_by_id(self, customer_id):
        """Get customer by ID."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM customers WHERE id = ?", (customer_id,))
        return cursor.fetchone()
    
    def add_customer(self, name, phone, email=""):
        """Add a new customer."""
        cursor = self.conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO customers (name, phone, email) VALUES (?, ?, ?)",
                (name, phone, email)
            )
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error adding customer: {e}")
            return None
    
    def update_customer(self, customer_id, name, phone, email=""):
        """Update customer information."""
        cursor = self.conn.cursor()
        try:
            cursor.execute(
                "UPDATE customers SET name = ?, phone = ?, email = ? WHERE id = ?",
                (name, phone, email, customer_id)
            )
            self.conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Error updating customer: {e}")
            return False
    
    def delete_customer(self, customer_id):
        """Delete a customer."""
        cursor = self.conn.cursor()
        try:
            # Delete related records first
            cursor.execute("DELETE FROM attendance WHERE customer_id = ?", (customer_id,))
            cursor.execute("DELETE FROM subscriptions WHERE customer_id = ?", (customer_id,))
            cursor.execute("DELETE FROM customers WHERE id = ?", (customer_id,))
            self.conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Error deleting customer: {e}")
            return False
    
    def search_customers(self, query):
        """Search customers by name or phone."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT * FROM customers 
            WHERE name LIKE ? OR phone LIKE ? OR email LIKE ?
            ORDER BY name
        """, (f"%{query}%", f"%{query}%", f"%{query}%"))
        return cursor.fetchall()
    
    def get_all_trainers(self):
        """Get all trainers."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM trainers ORDER BY name")
        return cursor.fetchall()
    
    def get_trainer_by_id(self, trainer_id):
        """Get trainer by ID."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM trainers WHERE id = ?", (trainer_id,))
        return cursor.fetchone()
    
    def add_trainer(self, name, specialty, phone, email=""):
        """Add a new trainer."""
        cursor = self.conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO trainers (name, specialty, phone, email) VALUES (?, ?, ?, ?)",
                (name, specialty, phone, email)
            )
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error adding trainer: {e}")
            return None
    
    def update_trainer(self, trainer_id, name, specialty, phone, email=""):
        """Update trainer information."""
        cursor = self.conn.cursor()
        try:
            cursor.execute(
                "UPDATE trainers SET name = ?, specialty = ?, phone = ?, email = ? WHERE id = ?",
                (name, specialty, phone, email, trainer_id)
            )
            self.conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Error updating trainer: {e}")
            return False
    
    def delete_trainer(self, trainer_id):
        """Delete a trainer."""
        cursor = self.conn.cursor()
        try:
            cursor.execute("DELETE FROM trainers WHERE id = ?", (trainer_id,))
            self.conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Error deleting trainer: {e}")
            return False
    
    def get_all_subscriptions(self):
        """Get all subscriptions with customer details."""
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT s.*, c.name as customer_name, 
                   CASE 
                       WHEN s.end_date < date('now') THEN 'Expired'
                       WHEN s.end_date BETWEEN date('now') AND date('now', '+7 days') THEN 'Expiring Soon'
                       ELSE 'Active'
                   END as status
            FROM subscriptions s
            JOIN customers c ON s.customer_id = c.id
            ORDER BY s.start_date DESC
        ''')
        return cursor.fetchall()
    
    def get_subscription_by_id(self, subscription_id):
        """Get subscription by ID."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT s.*, c.name as customer_name,
                   CASE 
                       WHEN s.end_date < date('now') THEN 'Expired'
                       WHEN s.end_date BETWEEN date('now') AND date('now', '+7 days') THEN 'Expiring Soon'
                       ELSE 'Active'
                   END as status
            FROM subscriptions s
            JOIN customers c ON s.customer_id = c.id
            WHERE s.id = ?
        """, (subscription_id,))
        return cursor.fetchone()
    
    def add_subscription(self, customer_id, subscription_type, start_date, end_date, price):
        """Add a new subscription."""
        cursor = self.conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO subscriptions (customer_id, package_id, start_date, end_date, price, subscription_type) VALUES (?, ?, ?, ?, ?, ?)",
                (customer_id, 1, start_date, end_date, price, subscription_type)  # package_id=1 as placeholder
            )
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error adding subscription: {e}")
            return None
    
    def update_subscription(self, subscription_id, customer_id, subscription_type, start_date, end_date, price):
        """Update subscription information."""
        cursor = self.conn.cursor()
        try:
            cursor.execute(
                "UPDATE subscriptions SET customer_id = ?, subscription_type = ?, start_date = ?, end_date = ?, price = ? WHERE id = ?",
                (customer_id, subscription_type, start_date, end_date, price, subscription_id)
            )
            self.conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Error updating subscription: {e}")
            return False
    
    def delete_subscription(self, subscription_id):
        """Delete a subscription."""
        cursor = self.conn.cursor()
        try:
            cursor.execute("DELETE FROM subscriptions WHERE id = ?", (subscription_id,))
            self.conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Error deleting subscription: {e}")
            return False
    
    def get_attendance_records(self):
        """Get all attendance records with customer details."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT a.*, c.name as customer_name
            FROM attendance a
            JOIN customers c ON a.customer_id = c.id
            ORDER BY a.check_in_time DESC
        """)
        return cursor.fetchall()
    
    def add_attendance(self, customer_id):
        """Add a new attendance record (check-in)."""
        cursor = self.conn.cursor()
        try:
            check_in_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute(
                "INSERT INTO attendance (customer_id, check_in_time) VALUES (?, ?)",
                (customer_id, check_in_time)
            )
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error adding attendance: {e}")
            return None
    
    def check_out_attendance(self, attendance_id):
        """Check out an attendance record."""
        cursor = self.conn.cursor()
        try:
            check_out_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute(
                "UPDATE attendance SET check_out_time = ? WHERE id = ? AND check_out_time IS NULL",
                (check_out_time, attendance_id)
            )
            self.conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Error checking out attendance: {e}")
            return False
    
    def delete_attendance(self, attendance_id):
        """Delete an attendance record."""
        cursor = self.conn.cursor()
        try:
            cursor.execute("DELETE FROM attendance WHERE id = ?", (attendance_id,))
            self.conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Error deleting attendance: {e}")
            return False
    
    def close(self):
        """Close database connection."""
        self.conn.close()

class LoginScreen:
    """Login screen for the Gym Management System."""
    
    def __init__(self, db, on_success):
        self.db = db
        self.on_success = on_success
        self.root = tk.Tk()
        self.root.title("Gym Management System - Login")
        self.root.geometry("500x400")
        self.root.configure(bg=Colors.LIGHT)
        
        # Center the window
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the login screen UI."""
        # Main container
        main_frame = tk.Frame(self.root, bg=Colors.LIGHT)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)
        
        # Logo/Icon area
        logo_frame = tk.Frame(main_frame, bg=Colors.CARD_BG, relief=tk.RAISED, bd=2)
        logo_frame.pack(fill=tk.X, pady=(0, 20))
        
        # App title
        title_label = tk.Label(logo_frame, text="GYM PRO", 
                              font=("Arial", 36, "bold"), 
                              fg=Colors.PRIMARY, bg=Colors.CARD_BG)
        title_label.pack(pady=(20, 5))
        
        subtitle_label = tk.Label(logo_frame, text="Management System", 
                                  font=("Arial", 16, "bold"), 
                                  fg=Colors.DARK, bg=Colors.CARD_BG)
        subtitle_label.pack(pady=(0, 20))
        
        # Login form
        form_frame = tk.Frame(main_frame, bg=Colors.CARD_BG, relief=tk.RAISED, bd=2)
        form_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Username
        username_label = tk.Label(form_frame, text="Username:", 
                                 font=("Arial", 12, "bold"), 
                                 fg=Colors.DARK, bg=Colors.CARD_BG)
        username_label.pack(anchor=tk.W, padx=20, pady=(20, 5))
        
        self.username_entry = tk.Entry(form_frame, font=("Arial", 12), 
                                     relief=tk.SOLID, bd=2, 
                                     bg=Colors.CARD_BG)
        self.username_entry.pack(fill=tk.X, padx=20, pady=(0, 10))
        
        # Password
        password_label = tk.Label(form_frame, text="Password:", 
                                 font=("Arial", 12, "bold"), 
                                 fg=Colors.DARK, bg=Colors.CARD_BG)
        password_label.pack(anchor=tk.W, padx=20, pady=(0, 5))
        
        self.password_entry = tk.Entry(form_frame, font=("Arial", 12), 
                                     show="*", relief=tk.SOLID, bd=2, 
                                     bg=Colors.CARD_BG)
        self.password_entry.pack(fill=tk.X, padx=20, pady=(0, 20))
        
        # Login button
        login_button = tk.Button(form_frame, text="LOGIN", 
                               font=("Arial", 14, "bold"), 
                               bg=Colors.PRIMARY, fg="white", 
                               relief=tk.FLAT, bd=0,
                               command=self.login)
        login_button.pack(fill=tk.X, padx=20, pady=(0, 20))
        
        # Version info
        version_label = tk.Label(main_frame, text="v2.0 - Enhanced Edition", 
                                font=("Arial", 10), 
                                fg="#999999", bg=Colors.LIGHT)
        version_label.pack(pady=(10, 0))
        
        # Bind Enter key to login
        self.root.bind('<Return>', lambda e: self.login())
    
    def login(self):
        """Handle login attempt."""
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
        
        if self.db.authenticate_user(username, password):
            self.root.destroy()
            self.on_success()
        else:
            messagebox.showerror("Error", "Invalid username or password")
    
    def run(self):
        """Run the login screen."""
        self.root.mainloop()

class Dashboard:
    """Dashboard widget showing system overview and statistics."""
    
    def __init__(self, parent, db):
        self.parent = parent
        self.db = db
        self.setup_ui()
        self.update_data()
    
    def setup_ui(self):
        """Setup the dashboard UI."""
        # Main frame
        main_frame = tk.Frame(self.parent, bg=Colors.LIGHT)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=Colors.CARD_BG, relief=tk.RAISED, bd=2)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(header_frame, text="Dashboard", 
                              font=("Arial", 24, "bold"), 
                              fg=Colors.DARK, bg=Colors.CARD_BG)
        title_label.pack(pady=20)
        
        # Statistics cards
        stats_frame = tk.Frame(main_frame, bg=Colors.LIGHT)
        stats_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create 6 statistics cards in a 2x3 grid
        self.cards = {}
        
        # Row 1
        row1_frame = tk.Frame(stats_frame, bg=Colors.LIGHT)
        row1_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.cards['active_customers'] = self.create_stat_card(row1_frame, "Active Customers", "0", Colors.SUCCESS)
        self.cards['active_customers'].pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        self.cards['expired_subscriptions'] = self.create_stat_card(row1_frame, "Expired Subscriptions", "0", Colors.DANGER)
        self.cards['expired_subscriptions'].pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        self.cards['new_subscriptions'] = self.create_stat_card(row1_frame, "New Subscriptions (Last 30 Days)", "0", Colors.ACCENT)
        self.cards['new_subscriptions'].pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        # Row 2
        row2_frame = tk.Frame(stats_frame, bg=Colors.LIGHT)
        row2_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.cards['revenue'] = self.create_stat_card(row2_frame, "Monthly Revenue", "$0", Colors.SECONDARY)
        self.cards['revenue'].pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        self.cards['trainers'] = self.create_stat_card(row2_frame, "Active Trainers", "0", Colors.PRIMARY)
        self.cards['trainers'].pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        self.cards['attendance'] = self.create_stat_card(row2_frame, "Today's Attendance", "0", Colors.WARNING)
        self.cards['attendance'].pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        # Chart section
        chart_frame = tk.Frame(main_frame, bg=Colors.CARD_BG, relief=tk.RAISED, bd=2)
        chart_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        chart_title = tk.Label(chart_frame, text="New Subscriptions - Last 30 Days", 
                              font=("Arial", 18, "bold"), 
                              fg=Colors.DARK, bg=Colors.CARD_BG)
        chart_title.pack(pady=(20, 10))
        
        # Create matplotlib figure
        self.figure = Figure(figsize=(12, 4), facecolor=Colors.CARD_BG)
        self.canvas = FigureCanvasTkAgg(self.figure, chart_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Refresh button
        refresh_button = tk.Button(main_frame, text="Refresh Dashboard", 
                                  font=("Arial", 12, "bold"), 
                                  bg=Colors.ACCENT, fg="white", 
                                  relief=tk.FLAT, bd=0,
                                  command=self.update_data)
        refresh_button.pack(pady=(0, 20))
    
    def create_stat_card(self, parent, title, value, color):
        """Create a statistics card widget."""
        card_frame = tk.Frame(parent, bg=Colors.CARD_BG, relief=tk.RAISED, bd=2)
        card_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Title
        title_label = tk.Label(card_frame, text=title, 
                              font=("Arial", 12, "bold"), 
                              fg=Colors.DARK, bg=Colors.CARD_BG)
        title_label.pack(pady=(15, 5))
        
        # Value
        value_label = tk.Label(card_frame, text=value, 
                             font=("Arial", 24, "bold"), 
                             fg=color, bg=Colors.CARD_BG)
        value_label.pack(pady=(0, 10))
        value_label.configure(name="value_label")
        
        # Progress bar
        progress = ttk.Progressbar(card_frame, length=200, mode='determinate')
        progress.pack(pady=(0, 15), padx=20)
        progress['value'] = 75  # Default value for visual appeal
        
        return card_frame
    
    def update_data(self):
        """Update dashboard data and refresh chart."""
        # Update statistics
        customer_count = self.db.get_customer_count()
        expired_count = self.db.get_expired_subscriptions_count()
        new_subscriptions = self.db.get_new_subscriptions_last_month()
        
        # Get additional stats
        trainers_count = len(self.db.get_all_trainers())
        today_attendance = self.db.get_today_attendance_count()
        
        # Update card values
        self.update_card_value('active_customers', str(customer_count))
        self.update_card_value('expired_subscriptions', str(expired_count))
        self.update_card_value('new_subscriptions', str(new_subscriptions))
        self.update_card_value('trainers', str(trainers_count))
        self.update_card_value('attendance', str(today_attendance))
        self.update_card_value('revenue', f"${new_subscriptions * 50}")  # Estimate revenue
        
        # Update chart
        self.update_chart()
    
    def update_card_value(self, card_name, value):
        """Update the value in a stat card."""
        card = self.cards[card_name]
        for widget in card.winfo_children():
            if widget.winfo_name() == "value_label":
                widget.config(text=value)
                break
    
    def update_chart(self):
        """Update the subscriptions chart."""
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        
        # Get data for the last 30 days
        data = self.db.get_new_subscriptions_daily_last_month()
        
        if data:
            dates = [row['day'] for row in data]
            counts = [row['count'] for row in data]
            
            # Modern line chart with gradient fill
            ax.plot(dates, counts, marker='o', linewidth=3, markersize=8, 
                   color=Colors.PRIMARY, markerfacecolor=Colors.ACCENT)
            
            # Add gradient fill
            ax.fill_between(dates, counts, alpha=0.3, color=Colors.PRIMARY)
            
            # Styling
            ax.set_xlabel('Date', fontsize=12, color=Colors.DARK)
            ax.set_ylabel('New Subscriptions', fontsize=12, color=Colors.DARK)
            ax.set_title('Daily New Subscriptions', fontsize=16, fontweight='bold', color=Colors.DARK)
            ax.grid(True, alpha=0.2, linestyle='--')
            
            # Customize background
            ax.set_facecolor(Colors.LIGHT)
            self.figure.patch.set_facecolor(Colors.CARD_BG)
            
            # Rotate x-axis labels for better readability
            plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
            
            # Remove top and right spines
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
        else:
            ax.text(0.5, 0.5, 'No data available', ha='center', va='center', 
                   transform=ax.transAxes, fontsize=16, color=Colors.DARK)
        
        self.figure.tight_layout()
        self.canvas.draw()

class GymManagementSystem:
    """Main Gym Management System application."""
    
    def __init__(self, db):
        self.db = db
        self.root = tk.Tk()
        self.root.title("Gym Management System - Enhanced Edition")
        self.root.geometry("1200x800")
        self.root.configure(bg=Colors.LIGHT)
        
        # Center the window
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the main application UI."""
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Style the notebook
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook.Tab', background=Colors.CARD_BG, foreground=Colors.DARK)
        style.map('TNotebook.Tab', background=[('selected', Colors.PRIMARY)], foreground=[('selected', 'white')])
        
        # Create tabs
        self.dashboard_frame = tk.Frame(self.notebook, bg=Colors.LIGHT)
        self.notebook.add(self.dashboard_frame, text="Dashboard")
        
        self.customers_frame = tk.Frame(self.notebook, bg=Colors.LIGHT)
        self.notebook.add(self.customers_frame, text="Customers")
        
        self.trainers_frame = tk.Frame(self.notebook, bg=Colors.LIGHT)
        self.notebook.add(self.trainers_frame, text="Trainers")
        
        self.subscriptions_frame = tk.Frame(self.notebook, bg=Colors.LIGHT)
        self.notebook.add(self.subscriptions_frame, text="Subscriptions")
        
        self.attendance_frame = tk.Frame(self.notebook, bg=Colors.LIGHT)
        self.notebook.add(self.attendance_frame, text="Attendance")
        
        self.reports_frame = tk.Frame(self.notebook, bg=Colors.LIGHT)
        self.notebook.add(self.reports_frame, text="Reports")
        
        # Initialize dashboard
        self.dashboard = Dashboard(self.dashboard_frame, self.db)
        
        # Create status bar
        self.status_bar = tk.Label(self.root, text="Ready - Gym Management System v2.0 Enhanced Edition", 
                                  bg=Colors.DARK, fg="white", font=("Arial", 10))
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Create menu bar
        self.create_menu_bar()
    
    def create_menu_bar(self):
        """Create the menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
    
    def show_about(self):
        """Show about dialog."""
        about_text = """Gym Management System v2.0 Enhanced Edition

A comprehensive desktop application for managing gym operations.

Features:
• Customer Management
• Trainer Management
• Subscription Management
• Attendance Tracking
• Reports & Analytics

Built with Tkinter and SQLite"""
        
        messagebox.showinfo("About Gym Management System", about_text)
    
    def run(self):
        """Run the application."""
        self.root.mainloop()

def main():
    """Main function to run the application."""
    # Initialize database
    db = Database()
    
    # Show login screen
    def on_login_success():
        app = GymManagementSystem(db)
        app.run()
    
    login = LoginScreen(db, on_login_success)
    login.run()

if __name__ == "__main__":
    main()