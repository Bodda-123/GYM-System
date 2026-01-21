"""
Database module for Gym Management System
Handles all SQLite database operations and connections.
"""

import sqlite3
from datetime import datetime, timedelta
from typing import List, Dict, Tuple, Optional

class Database:
    """Database class for managing SQLite operations for the Gym Management System."""
    
    def __init__(self, db_name="gym_management.db"):
        """Initialize database connection and create tables if they don't exist."""
        self.db_name = db_name
        self.conn = None
        self.connect()
        self.create_tables()
        self.seed_data()
    
    def connect(self):
        """Establish connection to the SQLite database."""
        try:
            self.conn = sqlite3.connect(self.db_name)
            self.conn.row_factory = sqlite3.Row  # Allow accessing columns by name
            return True
        except sqlite3.Error as e:
            print(f"Error connecting to database: {e}")
            return False
    
    def close(self):
        """Close the database connection."""
        if self.conn:
            self.conn.close()
            self.conn = None
    
    def create_tables(self):
        """Create all necessary tables for the gym management system."""
        cursor = self.conn.cursor()
        
        # Users table for login
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
        ''')
        
        # Customers table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT,
            join_date TEXT NOT NULL
        )
        ''')
        
        # Trainers table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS trainers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            specialty TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT
        )
        ''')
        
        # Packages table for subscription types
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS packages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            duration_months INTEGER NOT NULL,
            price REAL NOT NULL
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
            status TEXT NOT NULL DEFAULT 'active',
            FOREIGN KEY (customer_id) REFERENCES customers (id),
            FOREIGN KEY (package_id) REFERENCES packages (id)
        )
        ''')
        
        # Attendance table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers (id)
        )
        ''')
        
        self.conn.commit()
    
    def seed_data(self):
        """Seed initial data if tables are empty."""
        cursor = self.conn.cursor()
        
        # Add default admin user if not exists
        cursor.execute("SELECT * FROM users WHERE username = 'admin'")
        if not cursor.fetchone():
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", 
                          ("admin", "admin123"))
        
        # Add default packages if not exists
        cursor.execute("SELECT * FROM packages")
        if not cursor.fetchone():
            packages = [
                ("1 Month", 1, 50.0),
                ("3 Months", 3, 135.0),
                ("12 Months", 12, 480.0)
            ]
            cursor.executemany("INSERT INTO packages (name, duration_months, price) VALUES (?, ?, ?)", 
                              packages)
        
        self.conn.commit()
    
    def authenticate_user(self, username, password):
        """Authenticate user with username and password."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", 
                      (username, password))
        return cursor.fetchone() is not None
    
    def get_customer_count(self):
        """Get total number of customers."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM customers")
        return cursor.fetchone()[0]
    
    def get_expired_subscriptions_count(self):
        """Get number of expired subscriptions."""
        cursor = self.conn.cursor()
        today = datetime.now().strftime("%Y-%m-%d")
        cursor.execute("SELECT COUNT(*) FROM subscriptions WHERE end_date < ? AND status = 'active'", 
                      (today,))
        return cursor.fetchone()[0]
    
    def get_new_subscriptions_last_month(self):
        """Get number of new subscriptions in the last month."""
        cursor = self.conn.cursor()
        one_month_ago = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
        cursor.execute("SELECT COUNT(*) FROM subscriptions WHERE start_date >= ?", 
                      (one_month_ago,))
        return cursor.fetchone()[0]
    
    def get_new_subscriptions_daily_last_month(self):
        """Get daily count of new subscriptions for the last month for chart."""
        cursor = self.conn.cursor()
        one_month_ago = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
        cursor.execute('''
        SELECT date(start_date) as day, COUNT(*) as count 
        FROM subscriptions 
        WHERE start_date >= ? 
        GROUP BY day 
        ORDER BY day
        ''', (one_month_ago,))
        return cursor.fetchall()
    
    def add_customer(self, name, phone, email=""):
        """Add a new customer to the database."""
        cursor = self.conn.cursor()
        join_date = datetime.now().strftime("%Y-%m-%d")
        try:
            cursor.execute(
                "INSERT INTO customers (name, phone, email, join_date) VALUES (?, ?, ?, ?)",
                (name, phone, email, join_date)
            )
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error adding customer: {e}")
            return None
    
    def get_all_customers(self):
        """Get all customers from the database."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM customers ORDER BY name")
        return cursor.fetchall()
    
    def search_customers(self, query):
        """Search customers by name or phone."""
        cursor = self.conn.cursor()
        search_term = f"%{query}%"
        cursor.execute(
            "SELECT * FROM customers WHERE name LIKE ? OR phone LIKE ? ORDER BY name",
            (search_term, search_term)
        )
        return cursor.fetchall()
    
    def get_customer_by_id(self, customer_id):
        """Get customer by ID."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM customers WHERE id = ?", (customer_id,))
        return cursor.fetchone()
    
    def update_customer(self, customer_id, name, phone, email=""):
        """Update customer information."""
        cursor = self.conn.cursor()
        try:
            cursor.execute(
                "UPDATE customers SET name = ?, phone = ?, email = ? WHERE id = ?",
                (name, phone, email, customer_id)
            )
            self.conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error updating customer: {e}")
            return False
    
    def delete_customer(self, customer_id):
        """Delete a customer from the database."""
        cursor = self.conn.cursor()
        try:
            # First delete related records
            cursor.execute("DELETE FROM attendance WHERE customer_id = ?", (customer_id,))
            cursor.execute("DELETE FROM subscriptions WHERE customer_id = ?", (customer_id,))
            # Then delete the customer
            cursor.execute("DELETE FROM customers WHERE id = ?", (customer_id,))
            self.conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error deleting customer: {e}")
            return False
    
    def add_trainer(self, name, specialty, phone, email=""):
        """Add a new trainer to the database."""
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
    
    def get_all_trainers(self):
        """Get all trainers from the database."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM trainers ORDER BY name")
        return cursor.fetchall()
    
    def get_trainer_by_id(self, trainer_id):
        """Get trainer by ID."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM trainers WHERE id = ?", (trainer_id,))
        return cursor.fetchone()
    
    def update_trainer(self, trainer_id, name, specialty, phone, email=""):
        """Update trainer information."""
        cursor = self.conn.cursor()
        try:
            cursor.execute(
                "UPDATE trainers SET name = ?, specialty = ?, phone = ?, email = ? WHERE id = ?",
                (name, specialty, phone, email, trainer_id)
            )
            self.conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error updating trainer: {e}")
            return False
    
    def delete_trainer(self, trainer_id):
        """Delete a trainer from the database."""
        cursor = self.conn.cursor()
        try:
            cursor.execute("DELETE FROM trainers WHERE id = ?", (trainer_id,))
            self.conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error deleting trainer: {e}")
            return False
    
    def get_all_packages(self):
        """Get all subscription packages."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM packages ORDER BY duration_months")
        return cursor.fetchall()
    
    def get_package_by_id(self, package_id):
        """Get package by ID."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM packages WHERE id = ?", (package_id,))
        return cursor.fetchone()
    
    def add_subscription(self, customer_id, package_id):
        """Add a new subscription for a customer."""
        cursor = self.conn.cursor()
        package = self.get_package_by_id(package_id)
        if not package:
            return None
        
        start_date = datetime.now().strftime("%Y-%m-%d")
        end_date = (datetime.now() + timedelta(days=package['duration_months'] * 30)).strftime("%Y-%m-%d")
        
        try:
            cursor.execute(
                "INSERT INTO subscriptions (customer_id, package_id, start_date, end_date) VALUES (?, ?, ?, ?)",
                (customer_id, package_id, start_date, end_date)
            )
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error adding subscription: {e}")
            return None
    
    def get_customer_subscriptions(self, customer_id):
        """Get all subscriptions for a customer."""
        cursor = self.conn.cursor()
        cursor.execute('''
        SELECT s.*, p.name as package_name, p.duration_months, p.price
        FROM subscriptions s
        JOIN packages p ON s.package_id = p.id
        WHERE s.customer_id = ?
        ORDER BY s.start_date DESC
        ''', (customer_id,))
        return cursor.fetchall()
    
    def get_all_subscriptions(self):
        """Get all subscriptions with customer and package details."""
        cursor = self.conn.cursor()
        cursor.execute('''
        SELECT s.*, c.name as customer_name, p.name as package_name, p.duration_months, p.price
        FROM subscriptions s
        JOIN customers c ON s.customer_id = c.id
        JOIN packages p ON s.package_id = p.id
        ORDER BY s.start_date DESC
        ''')
        return cursor.fetchall()
    
    def get_expiring_subscriptions(self, days=3):
        """Get subscriptions expiring within the specified number of days."""
        cursor = self.conn.cursor()
        future_date = (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")
        today = datetime.now().strftime("%Y-%m-%d")
        
        cursor.execute('''
        SELECT s.*, c.name as customer_name, p.name as package_name
        FROM subscriptions s
        JOIN customers c ON s.customer_id = c.id
        JOIN packages p ON s.package_id = p.id
        WHERE s.end_date BETWEEN ? AND ? AND s.status = 'active'
        ORDER BY s.end_date
        ''', (today, future_date))
        return cursor.fetchall()
    
    def get_expired_subscriptions(self):
        """Get all expired subscriptions."""
        cursor = self.conn.cursor()
        today = datetime.now().strftime("%Y-%m-%d")
        
        cursor.execute('''
        SELECT s.*, c.name as customer_name, p.name as package_name
        FROM subscriptions s
        JOIN customers c ON s.customer_id = c.id
        JOIN packages p ON s.package_id = p.id
        WHERE s.end_date < ? AND s.status = 'active'
        ORDER BY s.end_date
        ''', (today,))
        return cursor.fetchall()
    
    def renew_subscription(self, subscription_id, package_id):
        """Renew a subscription with a new package."""
        cursor = self.conn.cursor()
        package = self.get_package_by_id(package_id)
        if not package:
            return False
        
        # Get the current subscription
        cursor.execute("SELECT * FROM subscriptions WHERE id = ?", (subscription_id,))
        subscription = cursor.fetchone()
        
        if not subscription:
            return False
        
        # Set current subscription to expired
        cursor.execute(
            "UPDATE subscriptions SET status = 'expired' WHERE id = ?",
            (subscription_id,)
        )
        
        # Create new subscription
        start_date = datetime.now().strftime("%Y-%m-%d")
        end_date = (datetime.now() + timedelta(days=package['duration_months'] * 30)).strftime("%Y-%m-%d")
        
        try:
            cursor.execute(
                "INSERT INTO subscriptions (customer_id, package_id, start_date, end_date) VALUES (?, ?, ?, ?)",
                (subscription['customer_id'], package_id, start_date, end_date)
            )
            self.conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error renewing subscription: {e}")
            return False
    
    def add_attendance(self, customer_id):
        """Add attendance record for a customer."""
        cursor = self.conn.cursor()
        now = datetime.now()
        date = now.strftime("%Y-%m-%d")
        time = now.strftime("%H:%M:%S")
        
        try:
            cursor.execute(
                "INSERT INTO attendance (customer_id, date, time) VALUES (?, ?, ?)",
                (customer_id, date, time)
            )
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error adding attendance: {e}")
            return None
    
    def get_attendance_records(self, limit=50):
        """Get recent attendance records."""
        cursor = self.conn.cursor()
        cursor.execute('''
        SELECT a.*, c.name as customer_name
        FROM attendance a
        JOIN customers c ON a.customer_id = c.id
        ORDER BY a.date DESC, a.time DESC
        LIMIT ?
        ''', (limit,))
        return cursor.fetchall()
    
    def get_monthly_payments_report(self, year, month):
        """Get monthly payments report."""
        cursor = self.conn.cursor()
        start_date = f"{year}-{month:02d}-01"
        
        # Calculate end date based on month
        if month == 12:
            end_date = f"{year+1}-01-01"
        else:
            end_date = f"{year}-{month+1:02d}-01"
        
        cursor.execute('''
        SELECT s.*, c.name as customer_name, p.name as package_name, p.price
        FROM subscriptions s
        JOIN customers c ON s.customer_id = c.id
        JOIN packages p ON s.package_id = p.id
        WHERE s.start_date >= ? AND s.start_date < ?
        ORDER BY s.start_date
        ''', (start_date, end_date))
        return cursor.fetchall()
    
    def get_monthly_revenue(self, year, month):
        """Calculate total revenue for a specific month."""
        cursor = self.conn.cursor()
        start_date = f"{year}-{month:02d}-01"
        
        # Calculate end date based on month
        if month == 12:
            end_date = f"{year+1}-01-01"
        else:
            end_date = f"{year}-{month+1:02d}-01"
        
        cursor.execute('''
        SELECT SUM(p.price) as total_revenue
        FROM subscriptions s
        JOIN packages p ON s.package_id = p.id
        WHERE s.start_date >= ? AND s.start_date < ?
        ''', (start_date, end_date))
        result = cursor.fetchone()
        return result['total_revenue'] if result['total_revenue'] else 0