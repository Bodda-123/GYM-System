"""
Gym Management System - Main Application
A comprehensive desktop application for managing gym operations using PyQt5 and SQLite.
"""

import sys
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional

from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem,
                             QComboBox, QDateEdit, QMessageBox, QTabWidget, QDialog,
                             QFormLayout, QDialogButtonBox, QSpinBox, QDoubleSpinBox,
                             QGroupBox, QGridLayout, QSplitter, QFrame, QHeaderView,
                             QStatusBar, QAction, QMenuBar, QFileDialog, QScrollArea)
from PyQt5.QtCore import Qt, QTimer, QDate, pyqtSignal
from PyQt5.QtGui import QIcon, QFont, QPixmap

import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

# Import database module
from db import Database

class LoginScreen(QDialog):
    """Login screen for the Gym Management System."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setWindowTitle("Gym Management System - Login")
        self.setFixedSize(400, 300)
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the login screen UI."""
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Gym Management System")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 18, QFont.Bold))
        layout.addWidget(title)
        
        # Login form
        form_layout = QFormLayout()
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter username")
        form_layout.addRow("Username:", self.username_input)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(QLineEdit.Password)
        form_layout.addRow("Password:", self.password_input)
        
        layout.addLayout(form_layout)
        
        # Login button
        login_btn = QPushButton("Login")
        login_btn.clicked.connect(self.login)
        login_btn.setFixedHeight(40)
        layout.addWidget(login_btn)
        
        # Add some space at the bottom
        layout.addSpacing(20)
        
        self.setLayout(layout)
    
    def login(self):
        """Handle login attempt."""
        username = self.username_input.text()
        password = self.password_input.text()
        
        if not username or not password:
            QMessageBox.warning(self, "Error", "Please enter both username and password")
            return
        
        if self.db.authenticate_user(username, password):
            self.accept()
        else:
            QMessageBox.warning(self, "Error", "Invalid username or password")

class Dashboard(QWidget):
    """Dashboard widget showing system overview and statistics."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setup_ui()
        self.update_data()
    
    def setup_ui(self):
        """Setup the dashboard UI."""
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Dashboard")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 20, QFont.Bold))
        layout.addWidget(title)
        
        # Statistics cards
        stats_layout = QHBoxLayout()
        
        # Active customers card
        self.active_customers_card = self.create_stat_card("Active Customers", "0")
        stats_layout.addWidget(self.active_customers_card)
        
        # Expired subscriptions card
        self.expired_subscriptions_card = self.create_stat_card("Expired Subscriptions", "0")
        stats_layout.addWidget(self.expired_subscriptions_card)
        
        # New subscriptions card
        self.new_subscriptions_card = self.create_stat_card("New Subscriptions (Last 30 Days)", "0")
        stats_layout.addWidget(self.new_subscriptions_card)
        
        layout.addLayout(stats_layout)
        
        # Chart section
        chart_group = QGroupBox("New Subscriptions - Last 30 Days")
        chart_layout = QVBoxLayout()
        
        # Create matplotlib figure
        self.figure = Figure(figsize=(10, 4))
        self.canvas = FigureCanvas(self.figure)
        chart_layout.addWidget(self.canvas)
        
        chart_group.setLayout(chart_layout)
        layout.addWidget(chart_group)
        
        # Refresh button
        refresh_btn = QPushButton("Refresh Dashboard")
        refresh_btn.clicked.connect(self.update_data)
        layout.addWidget(refresh_btn)
        
        layout.addStretch()
        self.setLayout(layout)
    
    def create_stat_card(self, title, value):
        """Create a statistics card widget."""
        card = QFrame()
        card.setFrameStyle(QFrame.Box)
        card.setStyleSheet("background-color: #f0f0f0; border-radius: 5px;")
        
        layout = QVBoxLayout()
        
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setFont(QFont("Arial", 12))
        layout.addWidget(title_label)
        
        value_label = QLabel(value)
        value_label.setAlignment(Qt.AlignCenter)
        value_label.setFont(QFont("Arial", 24, QFont.Bold))
        value_label.setObjectName("value_label")  # Add object name for easier finding
        layout.addWidget(value_label)
        
        card.setLayout(layout)
        return card
    
    def update_data(self):
        """Update dashboard data and refresh chart."""
        # Update statistics
        customer_count = self.db.get_customer_count()
        expired_count = self.db.get_expired_subscriptions_count()
        new_subscriptions = self.db.get_new_subscriptions_last_month()
        
        # Update card values
        active_label = self.active_customers_card.findChild(QLabel, "value_label")
        if active_label:
            active_label.setText(str(customer_count))
        
        expired_label = self.expired_subscriptions_card.findChild(QLabel, "value_label")
        if expired_label:
            expired_label.setText(str(expired_count))
        
        new_label = self.new_subscriptions_card.findChild(QLabel, "value_label")
        if new_label:
            new_label.setText(str(new_subscriptions))
        
        # Update chart
        self.update_chart()
    
    def update_chart(self):
        """Update the subscriptions chart."""
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        
        # Get data for the last 30 days
        data = self.db.get_new_subscriptions_daily_last_month()
        
        if data:
            dates = [row['day'] for row in data]
            counts = [row['count'] for row in data]
            
            ax.plot(dates, counts, marker='o', linewidth=2, markersize=6)
            ax.set_xlabel('Date')
            ax.set_ylabel('New Subscriptions')
            ax.set_title('Daily New Subscriptions')
            ax.grid(True, alpha=0.3)
            
            # Rotate x-axis labels for better readability
            plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
        else:
            ax.text(0.5, 0.5, 'No data available', ha='center', va='center', transform=ax.transAxes)
        
        self.figure.tight_layout()
        self.canvas.draw()

class CustomerManager(QWidget):
    """Customer management widget."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setup_ui()
        self.load_customers()
    
    def setup_ui(self):
        """Setup the customer management UI."""
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Customer Management")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 18, QFont.Bold))
        layout.addWidget(title)
        
        # Search section
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by name or phone...")
        self.search_input.textChanged.connect(self.search_customers)
        search_layout.addWidget(self.search_input)
        
        add_btn = QPushButton("Add Customer")
        add_btn.clicked.connect(self.add_customer)
        search_layout.addWidget(add_btn)
        
        layout.addLayout(search_layout)
        
        # Customers table
        self.customers_table = QTableWidget()
        self.customers_table.setColumnCount(4)
        self.customers_table.setHorizontalHeaderLabels(["ID", "Name", "Phone", "Email"])
        self.customers_table.horizontalHeader().setStretchLastSection(True)
        self.customers_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.customers_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.customers_table.doubleClicked.connect(self.edit_customer)
        layout.addWidget(self.customers_table)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        edit_btn = QPushButton("Edit")
        edit_btn.clicked.connect(self.edit_customer)
        button_layout.addWidget(edit_btn)
        
        delete_btn = QPushButton("Delete")
        delete_btn.clicked.connect(self.delete_customer)
        button_layout.addWidget(delete_btn)
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_customers)
        button_layout.addWidget(refresh_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def load_customers(self):
        """Load all customers into the table."""
        customers = self.db.get_all_customers()
        self.populate_table(customers)
    
    def search_customers(self):
        """Search customers based on input text."""
        query = self.search_input.text()
        if query:
            customers = self.db.search_customers(query)
        else:
            customers = self.db.get_all_customers()
        self.populate_table(customers)
    
    def populate_table(self, customers):
        """Populate the customers table with data."""
        self.customers_table.setRowCount(len(customers))
        
        for row, customer in enumerate(customers):
            self.customers_table.setItem(row, 0, QTableWidgetItem(str(customer['id'])))
            self.customers_table.setItem(row, 1, QTableWidgetItem(customer['name']))
            self.customers_table.setItem(row, 2, QTableWidgetItem(customer['phone']))
            self.customers_table.setItem(row, 3, QTableWidgetItem(customer['email'] or ''))
    
    def add_customer(self):
        """Open dialog to add a new customer."""
        dialog = CustomerDialog(self.db, self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_customers()
    
    def edit_customer(self):
        """Open dialog to edit selected customer."""
        selected_row = self.customers_table.currentRow()
        if selected_row >= 0:
            customer_id = int(self.customers_table.item(selected_row, 0).text())
            dialog = CustomerDialog(self.db, self, customer_id)
            if dialog.exec_() == QDialog.Accepted:
                self.load_customers()
        else:
            QMessageBox.warning(self, "Warning", "Please select a customer to edit")
    
    def delete_customer(self):
        """Delete selected customer."""
        selected_row = self.customers_table.currentRow()
        if selected_row >= 0:
            customer_id = int(self.customers_table.item(selected_row, 0).text())
            customer_name = self.customers_table.item(selected_row, 1).text()
            
            reply = QMessageBox.question(self, "Confirm Delete",
                                       f"Are you sure you want to delete {customer_name}?",
                                       QMessageBox.Yes | QMessageBox.No)
            
            if reply == QMessageBox.Yes:
                if self.db.delete_customer(customer_id):
                    self.load_customers()
                    QMessageBox.information(self, "Success", "Customer deleted successfully")
                else:
                    QMessageBox.warning(self, "Error", "Failed to delete customer")
        else:
            QMessageBox.warning(self, "Warning", "Please select a customer to delete")

class CustomerDialog(QDialog):
    """Dialog for adding/editing customers."""
    
    def __init__(self, db, parent=None, customer_id=None):
        super().__init__(parent)
        self.db = db
        self.customer_id = customer_id
        self.setWindowTitle("Add Customer" if customer_id is None else "Edit Customer")
        self.setFixedSize(400, 300)
        self.setup_ui()
        
        if customer_id:
            self.load_customer_data()
    
    def setup_ui(self):
        """Setup the customer dialog UI."""
        layout = QFormLayout()
        
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter customer name")
        layout.addRow("Name:", self.name_input)
        
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Enter phone number")
        layout.addRow("Phone:", self.phone_input)
        
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Enter email (optional)")
        layout.addRow("Email:", self.email_input)
        
        # Buttons
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.save_customer)
        buttons.rejected.connect(self.reject)
        layout.addRow(buttons)
        
        self.setLayout(layout)
    
    def load_customer_data(self):
        """Load customer data for editing."""
        customer = self.db.get_customer_by_id(self.customer_id)
        if customer:
            self.name_input.setText(customer['name'])
            self.phone_input.setText(customer['phone'])
            self.email_input.setText(customer['email'] or '')
    
    def save_customer(self):
        """Save customer data."""
        name = self.name_input.text().strip()
        phone = self.phone_input.text().strip()
        email = self.email_input.text().strip()
        
        if not name or not phone:
            QMessageBox.warning(self, "Error", "Name and phone are required")
            return
        
        if self.customer_id:
            # Update existing customer
            if self.db.update_customer(self.customer_id, name, phone, email):
                self.accept()
            else:
                QMessageBox.warning(self, "Error", "Failed to update customer")
        else:
            # Add new customer
            if self.db.add_customer(name, phone, email):
                self.accept()
            else:
                QMessageBox.warning(self, "Error", "Failed to add customer")

class TrainerManager(QWidget):
    """Trainer management widget."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setup_ui()
        self.load_trainers()
    
    def setup_ui(self):
        """Setup the trainer management UI."""
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Trainer Management")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 18, QFont.Bold))
        layout.addWidget(title)
        
        # Add button
        add_btn = QPushButton("Add Trainer")
        add_btn.clicked.connect(self.add_trainer)
        layout.addWidget(add_btn)
        
        # Trainers table
        self.trainers_table = QTableWidget()
        self.trainers_table.setColumnCount(5)
        self.trainers_table.setHorizontalHeaderLabels(["ID", "Name", "Specialty", "Phone", "Email"])
        self.trainers_table.horizontalHeader().setStretchLastSection(True)
        self.trainers_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.trainers_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.trainers_table.doubleClicked.connect(self.edit_trainer)
        layout.addWidget(self.trainers_table)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        edit_btn = QPushButton("Edit")
        edit_btn.clicked.connect(self.edit_trainer)
        button_layout.addWidget(edit_btn)
        
        delete_btn = QPushButton("Delete")
        delete_btn.clicked.connect(self.delete_trainer)
        button_layout.addWidget(delete_btn)
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_trainers)
        button_layout.addWidget(refresh_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def load_trainers(self):
        """Load all trainers into the table."""
        trainers = self.db.get_all_trainers()
        self.populate_table(trainers)
    
    def populate_table(self, trainers):
        """Populate the trainers table with data."""
        self.trainers_table.setRowCount(len(trainers))
        
        for row, trainer in enumerate(trainers):
            self.trainers_table.setItem(row, 0, QTableWidgetItem(str(trainer['id'])))
            self.trainers_table.setItem(row, 1, QTableWidgetItem(trainer['name']))
            self.trainers_table.setItem(row, 2, QTableWidgetItem(trainer['specialty']))
            self.trainers_table.setItem(row, 3, QTableWidgetItem(trainer['phone']))
            self.trainers_table.setItem(row, 4, QTableWidgetItem(trainer['email'] or ''))
    
    def add_trainer(self):
        """Open dialog to add a new trainer."""
        dialog = TrainerDialog(self.db, self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_trainers()
    
    def edit_trainer(self):
        """Open dialog to edit selected trainer."""
        selected_row = self.trainers_table.currentRow()
        if selected_row >= 0:
            trainer_id = int(self.trainers_table.item(selected_row, 0).text())
            dialog = TrainerDialog(self.db, self, trainer_id)
            if dialog.exec_() == QDialog.Accepted:
                self.load_trainers()
        else:
            QMessageBox.warning(self, "Warning", "Please select a trainer to edit")
    
    def delete_trainer(self):
        """Delete selected trainer."""
        selected_row = self.trainers_table.currentRow()
        if selected_row >= 0:
            trainer_id = int(self.trainers_table.item(selected_row, 0).text())
            trainer_name = self.trainers_table.item(selected_row, 1).text()
            
            reply = QMessageBox.question(self, "Confirm Delete",
                                       f"Are you sure you want to delete {trainer_name}?",
                                       QMessageBox.Yes | QMessageBox.No)
            
            if reply == QMessageBox.Yes:
                if self.db.delete_trainer(trainer_id):
                    self.load_trainers()
                    QMessageBox.information(self, "Success", "Trainer deleted successfully")
                else:
                    QMessageBox.warning(self, "Error", "Failed to delete trainer")
        else:
            QMessageBox.warning(self, "Warning", "Please select a trainer to delete")

class TrainerDialog(QDialog):
    """Dialog for adding/editing trainers."""
    
    def __init__(self, db, parent=None, trainer_id=None):
        super().__init__(parent)
        self.db = db
        self.trainer_id = trainer_id
        self.setWindowTitle("Add Trainer" if trainer_id is None else "Edit Trainer")
        self.setFixedSize(400, 300)
        self.setup_ui()
        
        if trainer_id:
            self.load_trainer_data()
    
    def setup_ui(self):
        """Setup the trainer dialog UI."""
        layout = QFormLayout()
        
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter trainer name")
        layout.addRow("Name:", self.name_input)
        
        self.specialty_input = QLineEdit()
        self.specialty_input.setPlaceholderText("Enter specialty")
        layout.addRow("Specialty:", self.specialty_input)
        
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Enter phone number")
        layout.addRow("Phone:", self.phone_input)
        
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Enter email (optional)")
        layout.addRow("Email:", self.email_input)
        
        # Buttons
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.save_trainer)
        buttons.rejected.connect(self.reject)
        layout.addRow(buttons)
        
        self.setLayout(layout)
    
    def load_trainer_data(self):
        """Load trainer data for editing."""
        trainer = self.db.get_trainer_by_id(self.trainer_id)
        if trainer:
            self.name_input.setText(trainer['name'])
            self.specialty_input.setText(trainer['specialty'])
            self.phone_input.setText(trainer['phone'])
            self.email_input.setText(trainer['email'] or '')
    
    def save_trainer(self):
        """Save trainer data."""
        name = self.name_input.text().strip()
        specialty = self.specialty_input.text().strip()
        phone = self.phone_input.text().strip()
        email = self.email_input.text().strip()
        
        if not name or not specialty or not phone:
            QMessageBox.warning(self, "Error", "Name, specialty, and phone are required")
            return
        
        if self.trainer_id:
            # Update existing trainer
            if self.db.update_trainer(self.trainer_id, name, specialty, phone, email):
                self.accept()
            else:
                QMessageBox.warning(self, "Error", "Failed to update trainer")
        else:
            # Add new trainer
            if self.db.add_trainer(name, specialty, phone, email):
                self.accept()
            else:
                QMessageBox.warning(self, "Error", "Failed to add trainer")

class SubscriptionManager(QWidget):
    """Subscription management widget."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setup_ui()
        self.load_subscriptions()
        self.check_expiring_subscriptions()
    
    def setup_ui(self):
        """Setup the subscription management UI."""
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Subscription Management")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 18, QFont.Bold))
        layout.addWidget(title)
        
        # Customer selection for new subscription
        customer_layout = QHBoxLayout()
        customer_layout.addWidget(QLabel("Customer:"))
        self.customer_combo = QComboBox()
        self.load_customers_combo()
        customer_layout.addWidget(self.customer_combo)
        
        package_layout = QHBoxLayout()
        package_layout.addWidget(QLabel("Package:"))
        self.package_combo = QComboBox()
        self.load_packages_combo()
        package_layout.addWidget(self.package_combo)
        
        add_sub_btn = QPushButton("Add Subscription")
        add_sub_btn.clicked.connect(self.add_subscription)
        package_layout.addWidget(add_sub_btn)
        
        layout.addLayout(customer_layout)
        layout.addLayout(package_layout)
        
        # Subscriptions table
        self.subscriptions_table = QTableWidget()
        self.subscriptions_table.setColumnCount(7)
        self.subscriptions_table.setHorizontalHeaderLabels(["ID", "Customer", "Package", "Start Date", "End Date", "Status", "Price"])
        self.subscriptions_table.horizontalHeader().setStretchLastSection(True)
        self.subscriptions_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.subscriptions_table.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.subscriptions_table)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        renew_btn = QPushButton("Renew Subscription")
        renew_btn.clicked.connect(self.renew_subscription)
        button_layout.addWidget(renew_btn)
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_subscriptions)
        button_layout.addWidget(refresh_btn)
        
        layout.addLayout(button_layout)
        
        # Expiring subscriptions section
        self.expiring_label = QLabel("No subscriptions expiring soon")
        self.expiring_label.setStyleSheet("color: orange; font-weight: bold;")
        layout.addWidget(self.expiring_label)
        
        self.setLayout(layout)
    
    def load_customers_combo(self):
        """Load customers into the combo box."""
        self.customer_combo.clear()
        customers = self.db.get_all_customers()
        for customer in customers:
            self.customer_combo.addItem(f"{customer['name']} ({customer['phone']})", customer['id'])
    
    def load_packages_combo(self):
        """Load packages into the combo box."""
        self.package_combo.clear()
        packages = self.db.get_all_packages()
        for package in packages:
            self.package_combo.addItem(f"{package['name']} - ${package['price']}", package['id'])
    
    def load_subscriptions(self):
        """Load all subscriptions into the table."""
        subscriptions = self.db.get_all_subscriptions()
        self.populate_table(subscriptions)
    
    def populate_table(self, subscriptions):
        """Populate the subscriptions table with data."""
        self.subscriptions_table.setRowCount(len(subscriptions))
        
        for row, subscription in enumerate(subscriptions):
            self.subscriptions_table.setItem(row, 0, QTableWidgetItem(str(subscription['id'])))
            self.subscriptions_table.setItem(row, 1, QTableWidgetItem(subscription['customer_name']))
            self.subscriptions_table.setItem(row, 2, QTableWidgetItem(subscription['package_name']))
            self.subscriptions_table.setItem(row, 3, QTableWidgetItem(subscription['start_date']))
            self.subscriptions_table.setItem(row, 4, QTableWidgetItem(subscription['end_date']))
            self.subscriptions_table.setItem(row, 5, QTableWidgetItem(subscription['status']))
            self.subscriptions_table.setItem(row, 6, QTableWidgetItem(f"${subscription['price']:.2f}"))
    
    def add_subscription(self):
        """Add a new subscription."""
        customer_id = self.customer_combo.currentData()
        package_id = self.package_combo.currentData()
        
        if customer_id is None or package_id is None:
            QMessageBox.warning(self, "Error", "Please select both customer and package")
            return
        
        if self.db.add_subscription(customer_id, package_id):
            self.load_subscriptions()
            QMessageBox.information(self, "Success", "Subscription added successfully")
        else:
            QMessageBox.warning(self, "Error", "Failed to add subscription")
    
    def renew_subscription(self):
        """Renew selected subscription."""
        selected_row = self.subscriptions_table.currentRow()
        if selected_row >= 0:
            subscription_id = int(self.subscriptions_table.item(selected_row, 0).text())
            
            # Create renewal dialog
            dialog = RenewalDialog(self.db, self)
            if dialog.exec_() == QDialog.Accepted:
                package_id = dialog.get_selected_package()
                if self.db.renew_subscription(subscription_id, package_id):
                    self.load_subscriptions()
                    QMessageBox.information(self, "Success", "Subscription renewed successfully")
                else:
                    QMessageBox.warning(self, "Error", "Failed to renew subscription")
        else:
            QMessageBox.warning(self, "Warning", "Please select a subscription to renew")
    
    def check_expiring_subscriptions(self):
        """Check for subscriptions expiring within 3 days."""
        expiring = self.db.get_expiring_subscriptions()
        if expiring:
            self.expiring_label.setText(f"⚠️ {len(expiring)} subscription(s) expiring within 3 days!")
        else:
            self.expiring_label.setText("No subscriptions expiring soon")

class RenewalDialog(QDialog):
    """Dialog for subscription renewal."""
    
    def __init__(self, db, parent=None):
        super().__init__(parent)
        self.db = db
        self.setWindowTitle("Renew Subscription")
        self.setFixedSize(400, 200)
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the renewal dialog UI."""
        layout = QVBoxLayout()
        
        layout.addWidget(QLabel("Select new package for renewal:"))
        
        self.package_combo = QComboBox()
        self.load_packages_combo()
        layout.addWidget(self.package_combo)
        
        # Buttons
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        
        self.setLayout(layout)
    
    def load_packages_combo(self):
        """Load packages into the combo box."""
        self.package_combo.clear()
        packages = self.db.get_all_packages()
        for package in packages:
            self.package_combo.addItem(f"{package['name']} - ${package['price']}", package['id'])
    
    def get_selected_package(self):
        """Get the selected package ID."""
        return self.package_combo.currentData()

class AttendanceManager(QWidget):
    """Attendance tracking widget."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setup_ui()
        self.load_attendance()
    
    def setup_ui(self):
        """Setup the attendance tracking UI."""
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Attendance Tracking")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 18, QFont.Bold))
        layout.addWidget(title)
        
        # Customer selection for attendance
        attendance_layout = QHBoxLayout()
        attendance_layout.addWidget(QLabel("Select Customer:"))
        self.customer_combo = QComboBox()
        self.load_customers_combo()
        attendance_layout.addWidget(self.customer_combo)
        
        check_in_btn = QPushButton("Check In")
        check_in_btn.clicked.connect(self.check_in)
        attendance_layout.addWidget(check_in_btn)
        
        layout.addLayout(attendance_layout)
        
        # Attendance records table
        self.attendance_table = QTableWidget()
        self.attendance_table.setColumnCount(4)
        self.attendance_table.setHorizontalHeaderLabels(["ID", "Customer", "Date", "Time"])
        self.attendance_table.horizontalHeader().setStretchLastSection(True)
        self.attendance_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.attendance_table.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.attendance_table)
        
        # Refresh button
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_attendance)
        layout.addWidget(refresh_btn)
        
        self.setLayout(layout)
    
    def load_customers_combo(self):
        """Load customers into the combo box."""
        self.customer_combo.clear()
        customers = self.db.get_all_customers()
        for customer in customers:
            self.customer_combo.addItem(f"{customer['name']} ({customer['phone']})", customer['id'])
    
    def load_attendance(self):
        """Load attendance records into the table."""
        attendance = self.db.get_attendance_records()
        self.populate_table(attendance)
    
    def populate_table(self, attendance):
        """Populate the attendance table with data."""
        self.attendance_table.setRowCount(len(attendance))
        
        for row, record in enumerate(attendance):
            self.attendance_table.setItem(row, 0, QTableWidgetItem(str(record['id'])))
            self.attendance_table.setItem(row, 1, QTableWidgetItem(record['customer_name']))
            self.attendance_table.setItem(row, 2, QTableWidgetItem(record['date']))
            self.attendance_table.setItem(row, 3, QTableWidgetItem(record['time']))
    
    def check_in(self):
        """Check in a customer."""
        customer_id = self.customer_combo.currentData()
        
        if customer_id is None:
            QMessageBox.warning(self, "Error", "Please select a customer")
            return
        
        if self.db.add_attendance(customer_id):
            self.load_attendance()
            QMessageBox.information(self, "Success", "Attendance recorded successfully")
        else:
            QMessageBox.warning(self, "Error", "Failed to record attendance")

class ReportsManager(QWidget):
    """Reports management widget."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the reports management UI."""
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Reports")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 18, QFont.Bold))
        layout.addWidget(title)
        
        # Report type selection
        report_group = QGroupBox("Generate Reports")
        report_layout = QVBoxLayout()
        
        # Expired subscriptions report
        expired_btn = QPushButton("Expired Subscriptions Report")
        expired_btn.clicked.connect(self.generate_expired_report)
        report_layout.addWidget(expired_btn)
        
        # Monthly payments report
        monthly_layout = QHBoxLayout()
        monthly_layout.addWidget(QLabel("Select Month:"))
        
        self.month_combo = QComboBox()
        months = ["January", "February", "March", "April", "May", "June",
                  "July", "August", "September", "October", "November", "December"]
        self.month_combo.addItems(months)
        self.month_combo.setCurrentIndex(datetime.now().month - 1)
        monthly_layout.addWidget(self.month_combo)
        
        self.year_spin = QSpinBox()
        self.year_spin.setRange(2020, 2030)
        self.year_spin.setValue(datetime.now().year)
        monthly_layout.addWidget(self.year_spin)
        
        monthly_btn = QPushButton("Generate Monthly Report")
        monthly_btn.clicked.connect(self.generate_monthly_report)
        monthly_layout.addWidget(monthly_btn)
        
        report_layout.addLayout(monthly_layout)
        
        report_group.setLayout(report_layout)
        layout.addWidget(report_group)
        
        # Report display area
        self.report_table = QTableWidget()
        self.report_table.setColumnCount(6)
        self.report_table.setHorizontalHeaderLabels(["ID", "Customer", "Package", "Start Date", "End Date", "Price"])
        self.report_table.horizontalHeader().setStretchLastSection(True)
        self.report_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.report_table.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.report_table)
        
        # Export buttons
        export_layout = QHBoxLayout()
        
        export_pdf_btn = QPushButton("Export to PDF")
        export_pdf_btn.clicked.connect(self.export_to_pdf)
        export_layout.addWidget(export_pdf_btn)
        
        export_excel_btn = QPushButton("Export to Excel")
        export_excel_btn.clicked.connect(self.export_to_excel)
        export_layout.addWidget(export_excel_btn)
        
        layout.addLayout(export_layout)
        
        self.setLayout(layout)
    
    def generate_expired_report(self):
        """Generate expired subscriptions report."""
        expired = self.db.get_expired_subscriptions()
        self.populate_expired_report(expired)
        
        if expired:
            QMessageBox.information(self, "Report Generated", f"Found {len(expired)} expired subscriptions")
        else:
            QMessageBox.information(self, "Report Generated", "No expired subscriptions found")
    
    def populate_expired_report(self, subscriptions):
        """Populate the report table with expired subscriptions."""
        self.report_table.setRowCount(len(subscriptions))
        
        for row, subscription in enumerate(subscriptions):
            self.report_table.setItem(row, 0, QTableWidgetItem(str(subscription['id'])))
            self.report_table.setItem(row, 1, QTableWidgetItem(subscription['customer_name']))
            self.report_table.setItem(row, 2, QTableWidgetItem(subscription['package_name']))
            self.report_table.setItem(row, 3, QTableWidgetItem(subscription['start_date']))
            self.report_table.setItem(row, 4, QTableWidgetItem(subscription['end_date']))
            self.report_table.setItem(row, 5, QTableWidgetItem(f"${subscription['price']:.2f}"))
    
    def generate_monthly_report(self):
        """Generate monthly payments report."""
        month = self.month_combo.currentIndex() + 1
        year = self.year_spin.value()
        
        payments = self.db.get_monthly_payments_report(year, month)
        self.populate_monthly_report(payments)
        
        if payments:
            total_revenue = self.db.get_monthly_revenue(year, month)
            QMessageBox.information(self, "Report Generated", 
                                  f"Found {len(payments)} payments. Total revenue: ${total_revenue:.2f}")
        else:
            QMessageBox.information(self, "Report Generated", "No payments found for selected month")
    
    def populate_monthly_report(self, payments):
        """Populate the report table with monthly payments."""
        self.report_table.setRowCount(len(payments))
        
        for row, payment in enumerate(payments):
            self.report_table.setItem(row, 0, QTableWidgetItem(str(payment['id'])))
            self.report_table.setItem(row, 1, QTableWidgetItem(payment['customer_name']))
            self.report_table.setItem(row, 2, QTableWidgetItem(payment['package_name']))
            self.report_table.setItem(row, 3, QTableWidgetItem(payment['start_date']))
            self.report_table.setItem(row, 4, QTableWidgetItem(payment['end_date']))
            self.report_table.setItem(row, 5, QTableWidgetItem(f"${payment['price']:.2f}"))
    
    def export_to_pdf(self):
        """Export current report to PDF."""
        # This is a placeholder for PDF export functionality
        # In a real implementation, you would use a library like ReportLab
        QMessageBox.information(self, "Export", "PDF export functionality would be implemented here")
    
    def export_to_excel(self):
        """Export current report to Excel."""
        # This is a placeholder for Excel export functionality
        # In a real implementation, you would use a library like pandas or openpyxl
        QMessageBox.information(self, "Export", "Excel export functionality would be implemented here")

class MainWindow(QMainWindow):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setWindowTitle("Gym Management System")
        self.setGeometry(100, 100, 1200, 800)
        self.setup_ui()
        self.setup_menu()
        self.setup_status_bar()
    
    def setup_ui(self):
        """Setup the main window UI."""
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout()
        
        # Tab widget
        self.tab_widget = QTabWidget()
        
        # Add tabs
        self.dashboard_tab = Dashboard(self.db)
        self.tab_widget.addTab(self.dashboard_tab, "Dashboard")
        
        self.customer_tab = CustomerManager(self.db)
        self.tab_widget.addTab(self.customer_tab, "Customers")
        
        self.trainer_tab = TrainerManager(self.db)
        self.tab_widget.addTab(self.trainer_tab, "Trainers")
        
        self.subscription_tab = SubscriptionManager(self.db)
        self.tab_widget.addTab(self.subscription_tab, "Subscriptions")
        
        self.attendance_tab = AttendanceManager(self.db)
        self.tab_widget.addTab(self.attendance_tab, "Attendance")
        
        self.reports_tab = ReportsManager(self.db)
        self.tab_widget.addTab(self.reports_tab, "Reports")
        
        main_layout.addWidget(self.tab_widget)
        central_widget.setLayout(main_layout)
    
    def setup_menu(self):
        """Setup the menu bar."""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def setup_status_bar(self):
        """Setup the status bar."""
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")
    
    def show_about(self):
        """Show about dialog."""
        QMessageBox.about(self, "About Gym Management System",
                         "Gym Management System v1.0\n\n"
                         "A comprehensive desktop application for managing gym operations.\n\n"
                         "Features:\n"
                         "• Customer Management\n"
                         "• Trainer Management\n"
                         "• Subscription Management\n"
                         "• Attendance Tracking\n"
                         "• Reports and Analytics\n\n"
                         "Built with PyQt5 and SQLite")
    
    def closeEvent(self, event):
        """Handle application close event."""
        self.db.close()
        event.accept()

def main():
    """Main function to run the application."""
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    # Show login screen
    db = Database()
    login = LoginScreen(db)
    
    if login.exec_() == QDialog.Accepted:
        # Login successful, show main window
        window = MainWindow()
        window.show()
        sys.exit(app.exec_())
    else:
        # Login failed or cancelled
        db.close()
        sys.exit(0)

if __name__ == "__main__":
    main()