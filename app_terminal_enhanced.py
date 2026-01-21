"""
Enhanced Gym Management System - Terminal Version
A comprehensive terminal-based application for managing gym operations.
Features colorful terminal UI with modern design elements.
"""

import sqlite3
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional

# Terminal Color Codes
class Colors:
    """Terminal color codes for enhanced UI."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"
    
    # Text Colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    
    # Bright Colors
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"
    
    # Background Colors
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"
    
    # Bright Background Colors
    BG_BRIGHT_BLACK = "\033[100m"
    BG_BRIGHT_RED = "\033[101m"
    BG_BRIGHT_GREEN = "\033[102m"
    BG_BRIGHT_YELLOW = "\033[103m"
    BG_BRIGHT_BLUE = "\033[104m"
    BG_BRIGHT_MAGENTA = "\033[105m"
    BG_BRIGHT_CYAN = "\033[106m"
    BG_BRIGHT_WHITE = "\033[107m"
    
    # Custom Colors for Gym Management
    PRIMARY = BRIGHT_BLUE    # Deep Blue
    SECONDARY = BRIGHT_MAGENTA  # Purple
    ACCENT = BRIGHT_YELLOW    # Orange
    SUCCESS = BRIGHT_GREEN    # Mint Green
    WARNING = YELLOW          # Yellow
    DANGER = BRIGHT_RED       # Red
    DARK = BLUE               # Dark Blue
    LIGHT = WHITE            # Light Gray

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
                (customer_id, 1, start_date, end_date, price, subscription_type)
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

class TerminalUI:
    """Terminal UI class for enhanced user experience."""
    
    @staticmethod
    def clear_screen():
        """Clear the terminal screen."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_header(title):
        """Print a styled header."""
        print(f"\n{Colors.BG_BRIGHT_BLUE}{Colors.WHITE}{Colors.BOLD}")
        print("=" * 60)
        print(f"  {title.center(56)}")
        print("=" * 60)
        print(f"{Colors.RESET}")
    
    @staticmethod
    def print_card(title, content, color=Colors.PRIMARY):
        """Print a styled card."""
        print(f"\n{Colors.BG_WHITE}{Colors.BLACK}{Colors.BOLD}")
        print("┌" + "─" * 58 + "┐")
        print(f"│ {title.ljust(56)} │")
        print("├" + "─" * 58 + "┤")
        for line in content.split('\n'):
            print(f"│ {line.ljust(56)} │")
        print("└" + "─" * 58 + "┘")
        print(f"{Colors.RESET}")
    
    @staticmethod
    def print_stat_card(title, value, color=Colors.PRIMARY):
        """Print a statistics card."""
        print(f"{Colors.BG_WHITE}{Colors.BLACK}")
        print("┌" + "─" * 20 + "┐")
        print(f"│ {Colors.BOLD}{title}{Colors.RESET}{Colors.BG_WHITE}{Colors.BLACK} │")
        print("├" + "─" * 20 + "┤")
        print(f"│ {color}{Colors.BOLD}{str(value).center(18)}{Colors.RESET}{Colors.BG_WHITE}{Colors.BLACK} │")
        print("└" + "─" * 20 + "┘")
        print(f"{Colors.RESET}")
    
    @staticmethod
    def print_menu(options):
        """Print a styled menu."""
        for i, option in enumerate(options, 1):
            print(f"  {Colors.PRIMARY}{i}.{Colors.RESET} {option}")
        print(f"\n  {Colors.DANGER}0.{Colors.RESET} Exit")
        print(f"\n{Colors.CYAN}Enter your choice: {Colors.RESET}", end="")
    
    @staticmethod
    def print_success(message):
        """Print a success message."""
        print(f"\n{Colors.BG_BRIGHT_GREEN}{Colors.BLACK}{Colors.BOLD} ✓ {message} {Colors.RESET}")
    
    @staticmethod
    def print_error(message):
        """Print an error message."""
        print(f"\n{Colors.BG_BRIGHT_RED}{Colors.WHITE}{Colors.BOLD} ✗ {message} {Colors.RESET}")
    
    @staticmethod
    def print_warning(message):
        """Print a warning message."""
        print(f"\n{Colors.BG_BRIGHT_YELLOW}{Colors.BLACK}{Colors.BOLD} ⚠ {message} {Colors.RESET}")
    
    @staticmethod
    def print_info(message):
        """Print an info message."""
        print(f"\n{Colors.BG_BRIGHT_CYAN}{Colors.BLACK}{Colors.BOLD} ℹ {message} {Colors.RESET}")
    
    @staticmethod
    def get_input(prompt, color=Colors.CYAN):
        """Get user input with styling."""
        print(f"{color}{prompt}: {Colors.RESET}", end="")
        return input().strip()
    
    @staticmethod
    def press_enter():
        """Wait for user to press enter."""
        print(f"\n{Colors.CYAN}Press Enter to continue...{Colors.RESET}")
        input()

class GymManagementSystem:
    """Main Gym Management System application."""
    
    def __init__(self):
        self.db = Database()
        self.ui = TerminalUI()
        self.running = True
    
    def login(self):
        """Handle user login."""
        self.ui.clear_screen()
        self.ui.print_header("GYM MANAGEMENT SYSTEM - ENHANCED EDITION")
        
        print(f"\n{Colors.BG_BRIGHT_WHITE}{Colors.BLACK}")
        print("┌" + "─" * 58 + "┐")
        print("│" + " ".center(58) + "│")
        print(f"│ {Colors.BOLD}GYM PRO{Colors.RESET}{Colors.BG_BRIGHT_WHITE}{Colors.BLACK} │")
        print(f"│ {Colors.BOLD}Management System{Colors.RESET}{Colors.BG_BRIGHT_WHITE}{Colors.BLACK} │")
        print("│" + " ".center(58) + "│")
        print("└" + "─" * 58 + "┘")
        print(f"{Colors.RESET}")
        
        print(f"\n{Colors.BRIGHT_CYAN}═══════════════════════════════════════════════════{Colors.RESET}")
        
        username = self.ui.get_input(f"{Colors.BOLD}Username")
        password = self.ui.get_input(f"{Colors.BOLD}Password")
        
        if self.db.authenticate_user(username, password):
            self.ui.print_success("Login successful!")
            return True
        else:
            self.ui.print_error("Invalid username or password")
            return False
    
    def show_dashboard(self):
        """Show the dashboard with statistics."""
        self.ui.clear_screen()
        self.ui.print_header("DASHBOARD")
        
        # Get statistics
        customer_count = self.db.get_customer_count()
        expired_count = self.db.get_expired_subscriptions_count()
        new_subscriptions = self.db.get_new_subscriptions_last_month()
        trainers_count = len(self.db.get_all_trainers())
        today_attendance = self.db.get_today_attendance_count()
        estimated_revenue = new_subscriptions * 50
        
        # Print statistics cards in a grid
        print(f"\n{Colors.BOLD}{Colors.PRIMARY}Statistics Overview{Colors.RESET}")
        print(f"{Colors.CYAN}═══════════════════════════════════════════════════{Colors.RESET}")
        
        # Row 1
        print(f"\n")
        self.ui.print_stat_card("Active Customers", customer_count, Colors.SUCCESS)
        print("  ", end="")
        self.ui.print_stat_card("Expired Subscriptions", expired_count, Colors.DANGER)
        print("  ", end="")
        self.ui.print_stat_card("New Subscriptions", new_subscriptions, Colors.ACCENT)
        
        # Row 2
        print(f"\n")
        self.ui.print_stat_card("Monthly Revenue", f"${estimated_revenue}", Colors.SECONDARY)
        print("  ", end="")
        self.ui.print_stat_card("Active Trainers", trainers_count, Colors.PRIMARY)
        print("  ", end="")
        self.ui.print_stat_card("Today's Attendance", today_attendance, Colors.WARNING)
        
        # Print ASCII chart
        print(f"\n{Colors.BOLD}{Colors.PRIMARY}New Subscriptions Trend (Last 30 Days){Colors.RESET}")
        print(f"{Colors.CYAN}═══════════════════════════════════════════════════{Colors.RESET}")
        
        # Simple ASCII chart
        chart_height = 5
        max_value = max(new_subscriptions, 1)
        
        for i in range(chart_height, 0, -1):
            line = ""
            threshold = (i / chart_height) * max_value
            line += f"{Colors.BRIGHT_BLUE}│{Colors.RESET} "
            for day in range(30):
                if new_subscriptions >= threshold:
                    line += f"{Colors.BRIGHT_GREEN}█{Colors.RESET}"
                else:
                    line += " "
                threshold -= max_value / chart_height
            print(line)
        
        print(f"{Colors.BRIGHT_BLUE}└─{Colors.RESET}" + "─" * 30 + f" {Colors.BOLD}{new_subscriptions} subscriptions{Colors.RESET}")
        
        self.ui.press_enter()
    
    def show_customers(self):
        """Show customer management."""
        while True:
            self.ui.clear_screen()
            self.ui.print_header("CUSTOMER MANAGEMENT")
            
            customers = self.db.get_all_customers()
            
            if customers:
                print(f"\n{Colors.BOLD}{Colors.PRIMARY}Customer List{Colors.RESET}")
                print(f"{Colors.CYAN}ID    Name                  Phone         Email{Colors.RESET}")
                print(f"{Colors.CYAN}─" * 60 + f"{Colors.RESET}")
                
                for customer in customers:
                    name = customer['name'][:20].ljust(20)
                    phone = customer['phone'][:13].ljust(13)
                    email = (customer['email'] or 'N/A')[:20].ljust(20)
                    print(f"{Colors.BRIGHT_WHITE}{customer['id']: <5}{Colors.RESET} {name} {phone} {email}")
            else:
                self.ui.print_warning("No customers found")
            
            print(f"\n{Colors.BOLD}{Colors.PRIMARY}Options:{Colors.RESET}")
            options = [
                "Add Customer",
                "Edit Customer",
                "Delete Customer",
                "Search Customers",
                "Back to Main Menu"
            ]
            self.ui.print_menu(options)
            
            try:
                choice = int(input())
                
                if choice == 0:
                    break
                elif choice == 1:
                    self.add_customer()
                elif choice == 2:
                    self.edit_customer()
                elif choice == 3:
                    self.delete_customer()
                elif choice == 4:
                    self.search_customers()
                elif choice == 5:
                    break
                else:
                    self.ui.print_error("Invalid choice")
            except ValueError:
                self.ui.print_error("Please enter a valid number")
    
    def add_customer(self):
        """Add a new customer."""
        self.ui.clear_screen()
        self.ui.print_header("ADD CUSTOMER")
        
        name = self.ui.get_input("Customer Name")
        phone = self.ui.get_input("Phone Number")
        email = self.ui.get_input("Email (optional)")
        
        if name and phone:
            if self.db.add_customer(name, phone, email):
                self.ui.print_success("Customer added successfully!")
            else:
                self.ui.print_error("Failed to add customer")
        else:
            self.ui.print_error("Name and phone are required")
        
        self.ui.press_enter()
    
    def edit_customer(self):
        """Edit an existing customer."""
        self.ui.clear_screen()
        self.ui.print_header("EDIT CUSTOMER")
        
        try:
            customer_id = int(self.ui.get_input("Customer ID"))
            customer = self.db.get_customer_by_id(customer_id)
            
            if customer:
                print(f"\n{Colors.BOLD}Current Information:{Colors.RESET}")
                print(f"Name: {customer['name']}")
                print(f"Phone: {customer['phone']}")
                print(f"Email: {customer['email'] or 'N/A'}")
                
                print(f"\n{Colors.BOLD}New Information:{Colors.RESET}")
                name = self.ui.get_input("Name", Colors.SUCCESS)
                phone = self.ui.get_input("Phone", Colors.SUCCESS)
                email = self.ui.get_input("Email", Colors.SUCCESS)
                
                if name and phone:
                    if self.db.update_customer(customer_id, name, phone, email):
                        self.ui.print_success("Customer updated successfully!")
                    else:
                        self.ui.print_error("Failed to update customer")
                else:
                    self.ui.print_error("Name and phone are required")
            else:
                self.ui.print_error("Customer not found")
        except ValueError:
            self.ui.print_error("Please enter a valid customer ID")
        
        self.ui.press_enter()
    
    def delete_customer(self):
        """Delete a customer."""
        self.ui.clear_screen()
        self.ui.print_header("DELETE CUSTOMER")
        
        try:
            customer_id = int(self.ui.get_input("Customer ID"))
            customer = self.db.get_customer_by_id(customer_id)
            
            if customer:
                print(f"\n{Colors.WARNING}Are you sure you want to delete {customer['name']}?{Colors.RESET}")
                confirm = self.ui.get_input("Type 'yes' to confirm", Colors.DANGER)
                
                if confirm.lower() == 'yes':
                    if self.db.delete_customer(customer_id):
                        self.ui.print_success("Customer deleted successfully!")
                    else:
                        self.ui.print_error("Failed to delete customer")
                else:
                    self.ui.print_info("Deletion cancelled")
            else:
                self.ui.print_error("Customer not found")
        except ValueError:
            self.ui.print_error("Please enter a valid customer ID")
        
        self.ui.press_enter()
    
    def search_customers(self):
        """Search customers."""
        self.ui.clear_screen()
        self.ui.print_header("SEARCH CUSTOMERS")
        
        query = self.ui.get_input("Search by name, phone, or email")
        
        if query:
            customers = self.db.search_customers(query)
            
            if customers:
                print(f"\n{Colors.BOLD}{Colors.PRIMARY}Search Results{Colors.RESET}")
                print(f"{Colors.CYAN}ID    Name                  Phone         Email{Colors.RESET}")
                print(f"{Colors.CYAN}─" * 60 + f"{Colors.RESET}")
                
                for customer in customers:
                    name = customer['name'][:20].ljust(20)
                    phone = customer['phone'][:13].ljust(13)
                    email = (customer['email'] or 'N/A')[:20].ljust(20)
                    print(f"{Colors.BRIGHT_WHITE}{customer['id']: <5}{Colors.RESET} {name} {phone} {email}")
            else:
                self.ui.print_warning("No customers found matching your search")
        else:
            self.ui.print_error("Please enter a search term")
        
        self.ui.press_enter()
    
    def show_trainers(self):
        """Show trainer management."""
        while True:
            self.ui.clear_screen()
            self.ui.print_header("TRAINER MANAGEMENT")
            
            trainers = self.db.get_all_trainers()
            
            if trainers:
                print(f"\n{Colors.BOLD}{Colors.PRIMARY}Trainer List{Colors.RESET}")
                print(f"{Colors.CYAN}ID    Name                  Specialty      Phone         Email{Colors.RESET}")
                print(f"{Colors.CYAN}─" * 80 + f"{Colors.RESET}")
                
                for trainer in trainers:
                    name = trainer['name'][:20].ljust(20)
                    specialty = trainer['specialty'][:15].ljust(15)
                    phone = trainer['phone'][:13].ljust(13)
                    email = (trainer['email'] or 'N/A')[:15].ljust(15)
                    print(f"{Colors.BRIGHT_WHITE}{trainer['id']: <5}{Colors.RESET} {name} {specialty} {phone} {email}")
            else:
                self.ui.print_warning("No trainers found")
            
            print(f"\n{Colors.BOLD}{Colors.PRIMARY}Options:{Colors.RESET}")
            options = [
                "Add Trainer",
                "Edit Trainer",
                "Delete Trainer",
                "Back to Main Menu"
            ]
            self.ui.print_menu(options)
            
            try:
                choice = int(input())
                
                if choice == 0:
                    break
                elif choice == 1:
                    self.add_trainer()
                elif choice == 2:
                    self.edit_trainer()
                elif choice == 3:
                    self.delete_trainer()
                elif choice == 4:
                    break
                else:
                    self.ui.print_error("Invalid choice")
            except ValueError:
                self.ui.print_error("Please enter a valid number")
    
    def add_trainer(self):
        """Add a new trainer."""
        self.ui.clear_screen()
        self.ui.print_header("ADD TRAINER")
        
        name = self.ui.get_input("Trainer Name")
        specialty = self.ui.get_input("Specialty")
        phone = self.ui.get_input("Phone Number")
        email = self.ui.get_input("Email (optional)")
        
        if name and specialty and phone:
            if self.db.add_trainer(name, specialty, phone, email):
                self.ui.print_success("Trainer added successfully!")
            else:
                self.ui.print_error("Failed to add trainer")
        else:
            self.ui.print_error("Name, specialty, and phone are required")
        
        self.ui.press_enter()
    
    def edit_trainer(self):
        """Edit an existing trainer."""
        self.ui.clear_screen()
        self.ui.print_header("EDIT TRAINER")
        
        try:
            trainer_id = int(self.ui.get_input("Trainer ID"))
            trainer = self.db.get_trainer_by_id(trainer_id)
            
            if trainer:
                print(f"\n{Colors.BOLD}Current Information:{Colors.RESET}")
                print(f"Name: {trainer['name']}")
                print(f"Specialty: {trainer['specialty']}")
                print(f"Phone: {trainer['phone']}")
                print(f"Email: {trainer['email'] or 'N/A'}")
                
                print(f"\n{Colors.BOLD}New Information:{Colors.RESET}")
                name = self.ui.get_input("Name", Colors.SUCCESS)
                specialty = self.ui.get_input("Specialty", Colors.SUCCESS)
                phone = self.ui.get_input("Phone", Colors.SUCCESS)
                email = self.ui.get_input("Email", Colors.SUCCESS)
                
                if name and specialty and phone:
                    if self.db.update_trainer(trainer_id, name, specialty, phone, email):
                        self.ui.print_success("Trainer updated successfully!")
                    else:
                        self.ui.print_error("Failed to update trainer")
                else:
                    self.ui.print_error("Name, specialty, and phone are required")
            else:
                self.ui.print_error("Trainer not found")
        except ValueError:
            self.ui.print_error("Please enter a valid trainer ID")
        
        self.ui.press_enter()
    
    def delete_trainer(self):
        """Delete a trainer."""
        self.ui.clear_screen()
        self.ui.print_header("DELETE TRAINER")
        
        try:
            trainer_id = int(self.ui.get_input("Trainer ID"))
            trainer = self.db.get_trainer_by_id(trainer_id)
            
            if trainer:
                print(f"\n{Colors.WARNING}Are you sure you want to delete {trainer['name']}?{Colors.RESET}")
                confirm = self.ui.get_input("Type 'yes' to confirm", Colors.DANGER)
                
                if confirm.lower() == 'yes':
                    if self.db.delete_trainer(trainer_id):
                        self.ui.print_success("Trainer deleted successfully!")
                    else:
                        self.ui.print_error("Failed to delete trainer")
                else:
                    self.ui.print_info("Deletion cancelled")
            else:
                self.ui.print_error("Trainer not found")
        except ValueError:
            self.ui.print_error("Please enter a valid trainer ID")
        
        self.ui.press_enter()
    
    def show_main_menu(self):
        """Show the main menu."""
        while self.running:
            self.ui.clear_screen()
            self.ui.print_header("GYM MANAGEMENT SYSTEM - MAIN MENU")
            
            print(f"\n{Colors.BOLD}{Colors.PRIMARY}Welcome to Gym Management System!{Colors.RESET}")
            print(f"{Colors.CYAN}═══════════════════════════════════════════════════{Colors.RESET}")
            
            options = [
                "Dashboard",
                "Customer Management",
                "Trainer Management",
                "Subscription Management",
                "Attendance Management",
                "Reports & Analytics",
                "Exit"
            ]
            self.ui.print_menu(options)
            
            try:
                choice = int(input())
                
                if choice == 0 or choice == 7:
                    self.running = False
                    self.ui.print_success("Thank you for using Gym Management System!")
                elif choice == 1:
                    self.show_dashboard()
                elif choice == 2:
                    self.show_customers()
                elif choice == 3:
                    self.show_trainers()
                elif choice == 4:
                    self.show_subscriptions()
                elif choice == 5:
                    self.show_attendance()
                elif choice == 6:
                    self.show_reports()
                else:
                    self.ui.print_error("Invalid choice")
                    self.ui.press_enter()
            except ValueError:
                self.ui.print_error("Please enter a valid number")
                self.ui.press_enter()
    
    def show_subscriptions(self):
        """Show subscription management."""
        self.ui.clear_screen()
        self.ui.print_header("SUBSCRIPTION MANAGEMENT")
        
        subscriptions = self.db.get_all_subscriptions()
        
        if subscriptions:
            print(f"\n{Colors.BOLD}{Colors.PRIMARY}Subscription List{Colors.RESET}")
            print(f"{Colors.CYAN}ID    Customer             Type          Start Date    End Date      Status{Colors.RESET}")
            print(f"{Colors.CYAN}─" * 80 + f"{Colors.RESET}")
            
            for sub in subscriptions:
                customer = sub['customer_name'][:20].ljust(20)
                sub_type = sub['subscription_type'][:13].ljust(13)
                start_date = sub['start_date'][:12].ljust(12)
                end_date = sub['end_date'][:12].ljust(12)
                
                status_color = Colors.SUCCESS if sub['status'] == 'Active' else Colors.DANGER if sub['status'] == 'Expired' else Colors.WARNING
                status = f"{status_color}{sub['status']}{Colors.RESET}"
                
                print(f"{Colors.BRIGHT_WHITE}{sub['id']: <5}{Colors.RESET} {customer} {sub_type} {start_date} {end_date} {status}")
        else:
            self.ui.print_warning("No subscriptions found")
        
        self.ui.press_enter()
    
    def show_attendance(self):
        """Show attendance management."""
        self.ui.clear_screen()
        self.ui.print_header("ATTENDANCE MANAGEMENT")
        
        attendance = self.db.get_attendance_records()
        
        if attendance:
            print(f"\n{Colors.BOLD}{Colors.PRIMARY}Attendance Records{Colors.RESET}")
            print(f"{Colors.CYAN}ID    Customer             Check-in Time          Check-out Time        Duration{Colors.RESET}")
            print(f"{Colors.CYAN}─" * 90 + f"{Colors.RESET}")
            
            for record in attendance:
                customer = record['customer_name'][:20].ljust(20)
                check_in = record['check_in_time'][:22].ljust(22)
                check_out = (record['check_out_time'] or 'Active')[:22].ljust(22)
                
                # Calculate duration
                duration = "Active"
                if record['check_out_time']:
                    check_in_time = datetime.strptime(record['check_in_time'], '%Y-%m-%d %H:%M:%S')
                    check_out_time = datetime.strptime(record['check_out_time'], '%Y-%m-%d %H:%M:%S')
                    duration = str(check_out_time - check_in_time).split('.')[0]
                
                print(f"{Colors.BRIGHT_WHITE}{record['id']: <5}{Colors.RESET} {customer} {check_in} {check_out} {duration}")
        else:
            self.ui.print_warning("No attendance records found")
        
        self.ui.press_enter()
    
    def show_reports(self):
        """Show reports and analytics."""
        self.ui.clear_screen()
        self.ui.print_header("REPORTS & ANALYTICS")
        
        # Customer Report
        customers = self.db.get_customer_count()
        active_customers = customers
        expired_subscriptions = self.db.get_expired_subscriptions_count()
        
        self.ui.print_card("Customer Report", f"""
{Colors.BOLD}Total Customers:{Colors.RESET} {customers}
{Colors.BOLD}Active Subscriptions:{Colors.RESET} {active_customers}
{Colors.BOLD}Expired Subscriptions:{Colors.RESET} {expired_subscriptions}
""")
        
        # Revenue Report
        subscriptions = self.db.get_all_subscriptions()
        total_revenue = sum(sub['price'] for sub in subscriptions)
        new_subscriptions = self.db.get_new_subscriptions_last_month()
        
        self.ui.print_card("Revenue Report", f"""
{Colors.BOLD}Total Revenue:${Colors.RESET} {total_revenue:.2f}
{Colors.BOLD}Total Subscriptions:{Colors.RESET} {len(subscriptions)}
{Colors.BOLD}Average Revenue per Subscription:${Colors.RESET} {total_revenue/len(subscriptions) if subscriptions else 0:.2f}
{Colors.BOLD}New Subscriptions (30 days):{Colors.RESET} {new_subscriptions}
""")
        
        # Attendance Report
        attendance = self.db.get_attendance_records()
        total_attendance = len(attendance)
        today_attendance = self.db.get_today_attendance_count()
        
        completed_sessions = sum(1 for record in attendance if record['check_out_time'])
        active_sessions = total_attendance - completed_sessions
        
        self.ui.print_card("Attendance Report", f"""
{Colors.BOLD}Total Attendance Records:{Colors.RESET} {total_attendance}
{Colors.BOLD}Today's Attendance:{Colors.RESET} {today_attendance}
{Colors.BOLD}Completed Sessions:{Colors.RESET} {completed_sessions}
{Colors.BOLD}Active Sessions:{Colors.RESET} {active_sessions}
""")
        
        self.ui.press_enter()
    
    def run(self):
        """Run the application."""
        if self.login():
            self.show_main_menu()
        else:
            print(f"\n{Colors.DANGER}Login failed. Exiting...{Colors.RESET}")

def main():
    """Main function to run the application."""
    app = GymManagementSystem()
    app.run()

if __name__ == "__main__":
    main()