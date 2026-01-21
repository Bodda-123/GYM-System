"""
Enhanced Database Module for Gym Management System
Extends the original database with additional methods for the enhanced UI.
"""

import sqlite3
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Any

class Database:
    """Enhanced database class for gym management system."""
    
    def __init__(self, db_path="gym_management.db"):
        """Initialize database connection."""
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row  # Return rows as dictionaries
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
                
                subscriptions.append((customer_id, package_id, start_date, end_date, price))
            
            cursor.executemany(
                "INSERT INTO subscriptions (customer_id, package_id, start_date, end_date, price) VALUES (?, ?, ?, ?, ?)",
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
    
    def get_all_packages(self):
        """Get all packages."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM packages ORDER BY price")
        return cursor.fetchall()
    
    def get_package_by_id(self, package_id):
        """Get package by ID."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM packages WHERE id = ?", (package_id,))
        return cursor.fetchone()
    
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