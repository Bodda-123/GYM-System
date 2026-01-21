"""
Enhanced Gym Management System - Main Application
A comprehensive desktop application for managing gym operations using PyQt5 and SQLite.
Features modern UI/UX design with colors, shapes, and improved visual appeal.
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
                             QStatusBar, QAction, QMenuBar, QFileDialog, QScrollArea,
                             QProgressBar, QToolButton, QGraphicsDropShadowEffect)
from PyQt5.QtCore import Qt, QTimer, QDate, pyqtSignal, QSize, QRect
from PyQt5.QtGui import QIcon, QFont, QPixmap, QColor, QPalette, QLinearGradient, QBrush

import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

# Import enhanced database module
from db_enhanced import Database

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
    SHADOW = "rgba(0, 0, 0, 0.1)"

class ModernButton(QPushButton):
    """Modern styled button with hover effects."""
    
    def __init__(self, text, color=Colors.PRIMARY, parent=None):
        super().__init__(text, parent)
        self.color = color
        self.setup_style()
    
    def setup_style(self):
        """Setup modern button styling."""
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {self.color};
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-weight: bold;
                font-size: 14px;
                min-height: 40px;
            }}
            QPushButton:hover {{
                background-color: {self.adjust_color(self.color, 20)};
                transform: translateY(-2px);
            }}
            QPushButton:pressed {{
                background-color: {self.adjust_color(self.color, -20)};
                transform: translateY(0px);
            }}
        """)
    
    def adjust_color(self, color, amount):
        """Adjust color brightness."""
        color = QColor(color)
        h, s, l, a = color.getHsl()
        l = max(0, min(255, l + amount))
        new_color = QColor()
        new_color.setHsl(h, s, l, a)
        return new_color.name()

class ModernCard(QFrame):
    """Modern card widget with shadow and rounded corners."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_style()
    
    def setup_style(self):
        """Setup modern card styling."""
        self.setFrameStyle(QFrame.Box)
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.CARD_BG};
                border: 1px solid #E0E0E0;
                border-radius: 12px;
                padding: 20px;
            }}
        """)
        
        # Add shadow effect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(Colors.SHADOW))
        shadow.setOffset(0, 4)
        self.setGraphicsEffect(shadow)

class StatCard(ModernCard):
    """Statistics card with icon and value."""
    
    def __init__(self, title, value, icon_color=Colors.PRIMARY, parent=None):
        super().__init__(parent)
        self.title = title
        self.value = value
        self.icon_color = icon_color
        self.setup_ui()
    
    def setup_ui(self):
        """Setup stat card UI."""
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Title
        title_label = QLabel(self.title)
        title_label.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 14px;
                font-weight: 600;
            }}
        """)
        layout.addWidget(title_label)
        
        # Value
        value_label = QLabel(self.value)
        value_label.setStyleSheet(f"""
            QLabel {{
                color: {self.icon_color};
                font-size: 32px;
                font-weight: bold;
            }}
        """)
        value_label.setObjectName("value_label")
        layout.addWidget(value_label)
        
        # Progress bar (for visual appeal)
        progress = QProgressBar()
        progress.setRange(0, 100)
        progress.setValue(75)  # Default value for visual appeal
        progress.setStyleSheet(f"""
            QProgressBar {{
                border: none;
                background-color: #E0E0E0;
                border-radius: 10px;
                height: 6px;
                text-align: center;
            }}
            QProgressBar::chunk {{
                background-color: {self.icon_color};
                border-radius: 10px;
            }}
        """)
        layout.addWidget(progress)
        
        self.setLayout(layout)

class LoginScreen(QDialog):
    """Modern login screen for the Gym Management System."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setWindowTitle("Gym Management System - Login")
        self.setFixedSize(500, 400)
        self.setStyleSheet(f"background-color: {Colors.LIGHT};")
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the modern login screen UI."""
        # Main container
        main_widget = QWidget()
        main_layout = QVBoxLayout(main_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(40, 40, 40, 40)
        
        # Logo/Icon area
        logo_frame = ModernCard()
        logo_layout = QVBoxLayout(logo_frame)
        logo_layout.setAlignment(Qt.AlignCenter)
        
        # App title with gradient
        title = QLabel("GYM PRO")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.PRIMARY};
                font-size: 36px;
                font-weight: bold;
                letter-spacing: 2px;
            }}
        """)
        logo_layout.addWidget(title)
        
        subtitle = QLabel("Management System")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 16px;
                font-weight: 500;
            }}
        """)
        logo_layout.addWidget(subtitle)
        
        main_layout.addWidget(logo_frame)
        
        # Login form card
        form_card = ModernCard()
        form_layout = QFormLayout(form_card)
        form_layout.setSpacing(15)
        
        # Username input
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter username")
        self.username_input.setStyleSheet(f"""
            QLineEdit {{
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 12px;
                font-size: 14px;
                background-color: {Colors.CARD_BG};
            }}
            QLineEdit:focus {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        form_layout.addRow("Username:", self.username_input)
        
        # Password input
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setStyleSheet(self.username_input.styleSheet())
        form_layout.addRow("Password:", self.password_input)
        
        main_layout.addWidget(form_card)
        
        # Login button
        login_btn = ModernButton("LOGIN", Colors.PRIMARY)
        login_btn.clicked.connect(self.login)
        login_btn.setFixedHeight(50)
        main_layout.addWidget(login_btn)
        
        # Add version info
        version_label = QLabel("v2.0 - Enhanced Edition")
        version_label.setAlignment(Qt.AlignCenter)
        version_label.setStyleSheet(f"""
            QLabel {{
                color: #999999;
                font-size: 12px;
            }}
        """)
        main_layout.addWidget(version_label)
        
        # Set main layout
        layout = QVBoxLayout(self)
        layout.addWidget(main_widget)
    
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
    """Enhanced dashboard widget with modern design."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setStyleSheet(f"background-color: {Colors.LIGHT};")
        self.setup_ui()
        self.update_data()
    
    def setup_ui(self):
        """Setup the enhanced dashboard UI."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_card = ModernCard()
        header_layout = QHBoxLayout(header_card)
        
        title = QLabel("Dashboard")
        title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 28px;
                font-weight: bold;
            }}
        """)
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # Refresh button
        refresh_btn = ModernButton("Refresh", Colors.ACCENT)
        refresh_btn.clicked.connect(self.update_data)
        header_layout.addWidget(refresh_btn)
        
        layout.addWidget(header_card)
        
        # Statistics cards
        stats_layout = QGridLayout()
        stats_layout.setSpacing(15)
        
        # Active customers card
        self.active_customers_card = StatCard("Active Customers", "0", Colors.SUCCESS)
        stats_layout.addWidget(self.active_customers_card, 0, 0)
        
        # Expired subscriptions card
        self.expired_subscriptions_card = StatCard("Expired Subscriptions", "0", Colors.DANGER)
        stats_layout.addWidget(self.expired_subscriptions_card, 0, 1)
        
        # New subscriptions card
        self.new_subscriptions_card = StatCard("New Subscriptions (Last 30 Days)", "0", Colors.ACCENT)
        stats_layout.addWidget(self.new_subscriptions_card, 0, 2)
        
        # Total revenue card
        self.revenue_card = StatCard("Monthly Revenue", "$0", Colors.SECONDARY)
        stats_layout.addWidget(self.revenue_card, 1, 0)
        
        # Active trainers card
        self.trainers_card = StatCard("Active Trainers", "0", Colors.PRIMARY)
        stats_layout.addWidget(self.trainers_card, 1, 1)
        
        # Today's attendance card
        self.attendance_card = StatCard("Today's Attendance", "0", Colors.WARNING)
        stats_layout.addWidget(self.attendance_card, 1, 2)
        
        layout.addLayout(stats_layout)
        
        # Chart section
        chart_card = ModernCard()
        chart_layout = QVBoxLayout(chart_card)
        
        chart_title = QLabel("New Subscriptions - Last 30 Days")
        chart_title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 18px;
                font-weight: bold;
                margin-bottom: 10px;
            }}
        """)
        chart_layout.addWidget(chart_title)
        
        # Create matplotlib figure with modern styling
        self.figure = Figure(figsize=(12, 5), facecolor=Colors.CARD_BG)
        self.canvas = FigureCanvas(self.figure)
        chart_layout.addWidget(self.canvas)
        
        layout.addWidget(chart_card)
        
        layout.addStretch()
        self.setLayout(layout)
    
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
        self.update_card_value(self.active_customers_card, str(customer_count))
        self.update_card_value(self.expired_subscriptions_card, str(expired_count))
        self.update_card_value(self.new_subscriptions_card, str(new_subscriptions))
        self.update_card_value(self.trainers_card, str(trainers_count))
        self.update_card_value(self.attendance_card, str(today_attendance))
        self.update_card_value(self.revenue_card, f"${new_subscriptions * 50}")  # Estimate revenue
        
        # Update chart
        self.update_chart()
    
    def update_card_value(self, card, value):
        """Update the value in a stat card."""
        value_label = card.findChild(QLabel, "value_label")
        if value_label:
            value_label.setText(value)
    
    def update_chart(self):
        """Update the subscriptions chart with modern styling."""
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

class CustomerManager(QWidget):
    """Enhanced customer management widget."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setStyleSheet(f"background-color: {Colors.LIGHT};")
        self.setup_ui()
        self.load_customers()
    
    def setup_ui(self):
        """Setup the enhanced customer management UI."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_card = ModernCard()
        header_layout = QHBoxLayout(header_card)
        
        title = QLabel("Customer Management")
        title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 24px;
                font-weight: bold;
            }}
        """)
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # Add customer button
        add_btn = ModernButton("Add Customer", Colors.SUCCESS)
        add_btn.clicked.connect(self.add_customer)
        header_layout.addWidget(add_btn)
        
        layout.addWidget(header_card)
        
        # Search section
        search_card = ModernCard()
        search_layout = QHBoxLayout(search_card)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by name or phone...")
        self.search_input.setStyleSheet(f"""
            QLineEdit {{
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 12px;
                font-size: 14px;
                background-color: {Colors.CARD_BG};
                min-width: 300px;
            }}
            QLineEdit:focus {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        self.search_input.textChanged.connect(self.search_customers)
        search_layout.addWidget(self.search_input)
        
        search_layout.addStretch()
        
        # Filter options
        filter_label = QLabel("Filter:")
        filter_label.setStyleSheet(f"color: {Colors.DARK}; font-weight: bold;")
        search_layout.addWidget(filter_label)
        
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["All", "Active", "Expired"])
        self.filter_combo.setStyleSheet(f"""
            QComboBox {{
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                background-color: {Colors.CARD_BG};
                min-width: 120px;
            }}
            QComboBox::drop-down {{
                border: none;
            }}
            QComboBox::down-arrow {{
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid {Colors.DARK};
            }}
        """)
        search_layout.addWidget(self.filter_combo)
        
        layout.addWidget(search_card)
        
        # Customers table
        table_card = ModernCard()
        table_layout = QVBoxLayout(table_card)
        
        self.customers_table = QTableWidget()
        self.customers_table.setColumnCount(5)
        self.customers_table.setHorizontalHeaderLabels(["ID", "Name", "Phone", "Email", "Status"])
        self.customers_table.horizontalHeader().setStretchLastSection(True)
        self.customers_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.customers_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.customers_table.doubleClicked.connect(self.edit_customer)
        
        # Style the table
        self.customers_table.setStyleSheet(f"""
            QTableWidget {{
                border: none;
                gridline-color: #E0E0E0;
                background-color: {Colors.CARD_BG};
                alternate-background-color: #F8F9FA;
            }}
            QTableWidget::item {{
                padding: 10px;
                border-bottom: 1px solid #E0E0E0;
            }}
            QTableWidget::item:selected {{
                background-color: {Colors.PRIMARY};
                color: white;
            }}
            QHeaderView::section {{
                background-color: {Colors.PRIMARY};
                color: white;
                padding: 10px;
                border: none;
                font-weight: bold;
            }}
        """)
        
        table_layout.addWidget(self.customers_table)
        
        # Action buttons
        button_layout = QHBoxLayout()
        
        edit_btn = ModernButton("Edit", Colors.WARNING)
        edit_btn.clicked.connect(self.edit_customer)
        button_layout.addWidget(edit_btn)
        
        delete_btn = ModernButton("Delete", Colors.DANGER)
        delete_btn.clicked.connect(self.delete_customer)
        button_layout.addWidget(delete_btn)
        
        refresh_btn = ModernButton("Refresh", Colors.ACCENT)
        refresh_btn.clicked.connect(self.load_customers)
        button_layout.addWidget(refresh_btn)
        
        button_layout.addStretch()
        table_layout.addLayout(button_layout)
        
        layout.addWidget(table_card)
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
            
            # Status with color coding
            status_item = QTableWidgetItem("Active")
            status_item.setForeground(QColor(Colors.SUCCESS))
            self.customers_table.setItem(row, 4, status_item)
    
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
    """Enhanced dialog for adding/editing customers."""
    
    def __init__(self, db, parent=None, customer_id=None):
        super().__init__(parent)
        self.db = db
        self.customer_id = customer_id
        self.setWindowTitle("Add Customer" if customer_id is None else "Edit Customer")
        self.setFixedSize(500, 400)
        self.setStyleSheet(f"background-color: {Colors.LIGHT};")
        self.setup_ui()
        
        if customer_id:
            self.load_customer_data()
    
    def setup_ui(self):
        """Setup the enhanced customer dialog UI."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Header
        title = QLabel("Customer Information")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 24px;
                font-weight: bold;
                margin-bottom: 20px;
            }}
        """)
        layout.addWidget(title)
        
        # Form card
        form_card = ModernCard()
        form_layout = QFormLayout(form_card)
        form_layout.setSpacing(15)
        
        # Name input
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter customer name")
        self.name_input.setStyleSheet(f"""
            QLineEdit {{
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 12px;
                font-size: 14px;
                background-color: {Colors.CARD_BG};
            }}
            QLineEdit:focus {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        form_layout.addRow("Name:", self.name_input)
        
        # Phone input
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Enter phone number")
        self.phone_input.setStyleSheet(self.name_input.styleSheet())
        form_layout.addRow("Phone:", self.phone_input)
        
        # Email input
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Enter email (optional)")
        self.email_input.setStyleSheet(self.name_input.styleSheet())
        form_layout.addRow("Email:", self.email_input)
        
        layout.addWidget(form_card)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        save_btn = ModernButton("Save", Colors.SUCCESS)
        save_btn.clicked.connect(self.save_customer)
        button_layout.addWidget(save_btn)
        
        cancel_btn = ModernButton("Cancel", Colors.DANGER)
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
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
    """Enhanced trainer management widget."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setStyleSheet(f"background-color: {Colors.LIGHT};")
        self.setup_ui()
        self.load_trainers()
    
    def setup_ui(self):
        """Setup the enhanced trainer management UI."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_card = ModernCard()
        header_layout = QHBoxLayout(header_card)
        
        title = QLabel("Trainer Management")
        title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 24px;
                font-weight: bold;
            }}
        """)
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # Add trainer button
        add_btn = ModernButton("Add Trainer", Colors.SUCCESS)
        add_btn.clicked.connect(self.add_trainer)
        header_layout.addWidget(add_btn)
        
        layout.addWidget(header_card)
        
        # Trainers table
        table_card = ModernCard()
        table_layout = QVBoxLayout(table_card)
        
        self.trainers_table = QTableWidget()
        self.trainers_table.setColumnCount(5)
        self.trainers_table.setHorizontalHeaderLabels(["ID", "Name", "Specialty", "Phone", "Email"])
        self.trainers_table.horizontalHeader().setStretchLastSection(True)
        self.trainers_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.trainers_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.trainers_table.doubleClicked.connect(self.edit_trainer)
        
        # Style the table
        self.trainers_table.setStyleSheet(f"""
            QTableWidget {{
                border: none;
                gridline-color: #E0E0E0;
                background-color: {Colors.CARD_BG};
                alternate-background-color: #F8F9FA;
            }}
            QTableWidget::item {{
                padding: 10px;
                border-bottom: 1px solid #E0E0E0;
            }}
            QTableWidget::item:selected {{
                background-color: {Colors.PRIMARY};
                color: white;
            }}
            QHeaderView::section {{
                background-color: {Colors.PRIMARY};
                color: white;
                padding: 10px;
                border: none;
                font-weight: bold;
            }}
        """)
        
        table_layout.addWidget(self.trainers_table)
        
        # Action buttons
        button_layout = QHBoxLayout()
        
        edit_btn = ModernButton("Edit", Colors.WARNING)
        edit_btn.clicked.connect(self.edit_trainer)
        button_layout.addWidget(edit_btn)
        
        delete_btn = ModernButton("Delete", Colors.DANGER)
        delete_btn.clicked.connect(self.delete_trainer)
        button_layout.addWidget(delete_btn)
        
        refresh_btn = ModernButton("Refresh", Colors.ACCENT)
        refresh_btn.clicked.connect(self.load_trainers)
        button_layout.addWidget(refresh_btn)
        
        button_layout.addStretch()
        table_layout.addLayout(button_layout)
        
        layout.addWidget(table_card)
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
    """Enhanced dialog for adding/editing trainers."""
    
    def __init__(self, db, parent=None, trainer_id=None):
        super().__init__(parent)
        self.db = db
        self.trainer_id = trainer_id
        self.setWindowTitle("Add Trainer" if trainer_id is None else "Edit Trainer")
        self.setFixedSize(500, 450)
        self.setStyleSheet(f"background-color: {Colors.LIGHT};")
        self.setup_ui()
        
        if trainer_id:
            self.load_trainer_data()
    
    def setup_ui(self):
        """Setup the enhanced trainer dialog UI."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Header
        title = QLabel("Trainer Information")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 24px;
                font-weight: bold;
                margin-bottom: 20px;
            }}
        """)
        layout.addWidget(title)
        
        # Form card
        form_card = ModernCard()
        form_layout = QFormLayout(form_card)
        form_layout.setSpacing(15)
        
        # Name input
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter trainer name")
        self.name_input.setStyleSheet(f"""
            QLineEdit {{
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 12px;
                font-size: 14px;
                background-color: {Colors.CARD_BG};
            }}
            QLineEdit:focus {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        form_layout.addRow("Name:", self.name_input)
        
        # Specialty input
        self.specialty_input = QLineEdit()
        self.specialty_input.setPlaceholderText("Enter specialty (e.g., Yoga, Weight Training)")
        self.specialty_input.setStyleSheet(self.name_input.styleSheet())
        form_layout.addRow("Specialty:", self.specialty_input)
        
        # Phone input
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Enter phone number")
        self.phone_input.setStyleSheet(self.name_input.styleSheet())
        form_layout.addRow("Phone:", self.phone_input)
        
        # Email input
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Enter email (optional)")
        self.email_input.setStyleSheet(self.name_input.styleSheet())
        form_layout.addRow("Email:", self.email_input)
        
        layout.addWidget(form_card)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        save_btn = ModernButton("Save", Colors.SUCCESS)
        save_btn.clicked.connect(self.save_trainer)
        button_layout.addWidget(save_btn)
        
        cancel_btn = ModernButton("Cancel", Colors.DANGER)
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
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
    """Enhanced subscription management widget."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setStyleSheet(f"background-color: {Colors.LIGHT};")
        self.setup_ui()
        self.load_subscriptions()
    
    def setup_ui(self):
        """Setup the enhanced subscription management UI."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_card = ModernCard()
        header_layout = QHBoxLayout(header_card)
        
        title = QLabel("Subscription Management")
        title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 24px;
                font-weight: bold;
            }}
        """)
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # Add subscription button
        add_btn = ModernButton("Add Subscription", Colors.SUCCESS)
        add_btn.clicked.connect(self.add_subscription)
        header_layout.addWidget(add_btn)
        
        layout.addWidget(header_card)
        
        # Filter section
        filter_card = ModernCard()
        filter_layout = QHBoxLayout(filter_card)
        
        # Customer filter
        customer_label = QLabel("Customer:")
        customer_label.setStyleSheet(f"color: {Colors.DARK}; font-weight: bold;")
        filter_layout.addWidget(customer_label)
        
        self.customer_combo = QComboBox()
        self.customer_combo.addItem("All Customers")
        customers = self.db.get_all_customers()
        for customer in customers:
            self.customer_combo.addItem(f"{customer['name']} (ID: {customer['id']})", customer['id'])
        self.customer_combo.setStyleSheet(f"""
            QComboBox {{
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                background-color: {Colors.CARD_BG};
                min-width: 200px;
            }}
        """)
        filter_layout.addWidget(self.customer_combo)
        
        filter_layout.addStretch()
        
        # Status filter
        status_label = QLabel("Status:")
        status_label.setStyleSheet(f"color: {Colors.DARK}; font-weight: bold;")
        filter_layout.addWidget(status_label)
        
        self.status_combo = QComboBox()
        self.status_combo.addItems(["All", "Active", "Expired", "Expiring Soon"])
        self.status_combo.setStyleSheet(self.customer_combo.styleSheet())
        filter_layout.addWidget(self.status_combo)
        
        layout.addWidget(filter_card)
        
        # Subscriptions table
        table_card = ModernCard()
        table_layout = QVBoxLayout(table_card)
        
        self.subscriptions_table = QTableWidget()
        self.subscriptions_table.setColumnCount(6)
        self.subscriptions_table.setHorizontalHeaderLabels(["ID", "Customer", "Type", "Start Date", "End Date", "Status"])
        self.subscriptions_table.horizontalHeader().setStretchLastSection(True)
        self.subscriptions_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.subscriptions_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.subscriptions_table.doubleClicked.connect(self.edit_subscription)
        
        # Style the table
        self.subscriptions_table.setStyleSheet(f"""
            QTableWidget {{
                border: none;
                gridline-color: #E0E0E0;
                background-color: {Colors.CARD_BG};
                alternate-background-color: #F8F9FA;
            }}
            QTableWidget::item {{
                padding: 10px;
                border-bottom: 1px solid #E0E0E0;
            }}
            QTableWidget::item:selected {{
                background-color: {Colors.PRIMARY};
                color: white;
            }}
            QHeaderView::section {{
                background-color: {Colors.PRIMARY};
                color: white;
                padding: 10px;
                border: none;
                font-weight: bold;
            }}
        """)
        
        table_layout.addWidget(self.subscriptions_table)
        
        # Action buttons
        button_layout = QHBoxLayout()
        
        edit_btn = ModernButton("Edit", Colors.WARNING)
        edit_btn.clicked.connect(self.edit_subscription)
        button_layout.addWidget(edit_btn)
        
        delete_btn = ModernButton("Delete", Colors.DANGER)
        delete_btn.clicked.connect(self.delete_subscription)
        button_layout.addWidget(delete_btn)
        
        refresh_btn = ModernButton("Refresh", Colors.ACCENT)
        refresh_btn.clicked.connect(self.load_subscriptions)
        button_layout.addWidget(refresh_btn)
        
        button_layout.addStretch()
        table_layout.addLayout(button_layout)
        
        layout.addWidget(table_card)
        self.setLayout(layout)
    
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
            self.subscriptions_table.setItem(row, 2, QTableWidgetItem(subscription['subscription_type']))
            self.subscriptions_table.setItem(row, 3, QTableWidgetItem(subscription['start_date']))
            self.subscriptions_table.setItem(row, 4, QTableWidgetItem(subscription['end_date']))
            
            # Status with color coding
            status = subscription['status']
            status_item = QTableWidgetItem(status)
            
            if status == 'Active':
                status_item.setForeground(QColor(Colors.SUCCESS))
            elif status == 'Expired':
                status_item.setForeground(QColor(Colors.DANGER))
            elif status == 'Expiring Soon':
                status_item.setForeground(QColor(Colors.WARNING))
            
            self.subscriptions_table.setItem(row, 5, status_item)
    
    def add_subscription(self):
        """Open dialog to add a new subscription."""
        dialog = SubscriptionDialog(self.db, self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_subscriptions()
    
    def edit_subscription(self):
        """Open dialog to edit selected subscription."""
        selected_row = self.subscriptions_table.currentRow()
        if selected_row >= 0:
            subscription_id = int(self.subscriptions_table.item(selected_row, 0).text())
            dialog = SubscriptionDialog(self.db, self, subscription_id)
            if dialog.exec_() == QDialog.Accepted:
                self.load_subscriptions()
        else:
            QMessageBox.warning(self, "Warning", "Please select a subscription to edit")
    
    def delete_subscription(self):
        """Delete selected subscription."""
        selected_row = self.subscriptions_table.currentRow()
        if selected_row >= 0:
            subscription_id = int(self.subscriptions_table.item(selected_row, 0).text())
            customer_name = self.subscriptions_table.item(selected_row, 1).text()
            
            reply = QMessageBox.question(self, "Confirm Delete",
                                       f"Are you sure you want to delete subscription for {customer_name}?",
                                       QMessageBox.Yes | QMessageBox.No)
            
            if reply == QMessageBox.Yes:
                if self.db.delete_subscription(subscription_id):
                    self.load_subscriptions()
                    QMessageBox.information(self, "Success", "Subscription deleted successfully")
                else:
                    QMessageBox.warning(self, "Error", "Failed to delete subscription")
        else:
            QMessageBox.warning(self, "Warning", "Please select a subscription to delete")

class SubscriptionDialog(QDialog):
    """Enhanced dialog for adding/editing subscriptions."""
    
    def __init__(self, db, parent=None, subscription_id=None):
        super().__init__(parent)
        self.db = db
        self.subscription_id = subscription_id
        self.setWindowTitle("Add Subscription" if subscription_id is None else "Edit Subscription")
        self.setFixedSize(500, 500)
        self.setStyleSheet(f"background-color: {Colors.LIGHT};")
        self.setup_ui()
        
        if subscription_id:
            self.load_subscription_data()
    
    def setup_ui(self):
        """Setup the enhanced subscription dialog UI."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Header
        title = QLabel("Subscription Information")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 24px;
                font-weight: bold;
                margin-bottom: 20px;
            }}
        """)
        layout.addWidget(title)
        
        # Form card
        form_card = ModernCard()
        form_layout = QFormLayout(form_card)
        form_layout.setSpacing(15)
        
        # Customer selection
        self.customer_combo = QComboBox()
        customers = self.db.get_all_customers()
        for customer in customers:
            self.customer_combo.addItem(f"{customer['name']} (ID: {customer['id']})", customer['id'])
        self.customer_combo.setStyleSheet(f"""
            QComboBox {{
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                background-color: {Colors.CARD_BG};
            }}
        """)
        form_layout.addRow("Customer:", self.customer_combo)
        
        # Subscription type
        self.type_combo = QComboBox()
        self.type_combo.addItems(["Monthly", "Quarterly", "Yearly", "Weekly"])
        self.type_combo.setStyleSheet(self.customer_combo.styleSheet())
        form_layout.addRow("Subscription Type:", self.type_combo)
        
        # Start date
        self.start_date = QDateEdit()
        self.start_date.setDate(QDate.currentDate())
        self.start_date.setCalendarPopup(True)
        self.start_date.setStyleSheet(f"""
            QDateEdit {{
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                background-color: {Colors.CARD_BG};
            }}
        """)
        form_layout.addRow("Start Date:", self.start_date)
        
        # End date
        self.end_date = QDateEdit()
        self.end_date.setDate(QDate.currentDate().addMonths(1))
        self.end_date.setCalendarPopup(True)
        self.end_date.setStyleSheet(self.start_date.styleSheet())
        form_layout.addRow("End Date:", self.end_date)
        
        # Price
        self.price_input = QDoubleSpinBox()
        self.price_input.setRange(0, 10000)
        self.price_input.setValue(50.0)
        self.price_input.setPrefix("$")
        self.price_input.setStyleSheet(f"""
            QDoubleSpinBox {{
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                background-color: {Colors.CARD_BG};
            }}
        """)
        form_layout.addRow("Price:", self.price_input)
        
        layout.addWidget(form_card)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        save_btn = ModernButton("Save", Colors.SUCCESS)
        save_btn.clicked.connect(self.save_subscription)
        button_layout.addWidget(save_btn)
        
        cancel_btn = ModernButton("Cancel", Colors.DANGER)
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
    
    def load_subscription_data(self):
        """Load subscription data for editing."""
        subscription = self.db.get_subscription_by_id(self.subscription_id)
        if subscription:
            # Set customer
            index = self.customer_combo.findData(subscription['customer_id'])
            if index >= 0:
                self.customer_combo.setCurrentIndex(index)
            
            # Set subscription type
            index = self.type_combo.findText(subscription['subscription_type'])
            if index >= 0:
                self.type_combo.setCurrentIndex(index)
            
            # Set dates
            self.start_date.setDate(QDate.fromString(subscription['start_date'], 'yyyy-MM-dd'))
            self.end_date.setDate(QDate.fromString(subscription['end_date'], 'yyyy-MM-dd'))
            
            # Set price
            self.price_input.setValue(subscription['price'])
    
    def save_subscription(self):
        """Save subscription data."""
        customer_id = self.customer_combo.currentData()
        subscription_type = self.type_combo.currentText()
        start_date = self.start_date.date().toString('yyyy-MM-dd')
        end_date = self.end_date.date().toString('yyyy-MM-dd')
        price = self.price_input.value()
        
        if not customer_id:
            QMessageBox.warning(self, "Error", "Please select a customer")
            return
        
        if self.subscription_id:
            # Update existing subscription
            if self.db.update_subscription(self.subscription_id, customer_id, subscription_type, 
                                         start_date, end_date, price):
                self.accept()
            else:
                QMessageBox.warning(self, "Error", "Failed to update subscription")
        else:
            # Add new subscription
            if self.db.add_subscription(customer_id, subscription_type, start_date, end_date, price):
                self.accept()
            else:
                QMessageBox.warning(self, "Error", "Failed to add subscription")

class AttendanceManager(QWidget):
    """Enhanced attendance management widget."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setStyleSheet(f"background-color: {Colors.LIGHT};")
        self.setup_ui()
        self.load_attendance()
    
    def setup_ui(self):
        """Setup the enhanced attendance management UI."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_card = ModernCard()
        header_layout = QHBoxLayout(header_card)
        
        title = QLabel("Attendance Management")
        title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 24px;
                font-weight: bold;
            }}
        """)
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # Check-in button
        checkin_btn = ModernButton("Check In", Colors.SUCCESS)
        checkin_btn.clicked.connect(self.check_in)
        header_layout.addWidget(checkin_btn)
        
        layout.addWidget(header_card)
        
        # Quick check-in section
        quick_card = ModernCard()
        quick_layout = QHBoxLayout(quick_card)
        
        quick_label = QLabel("Quick Check-in:")
        quick_label.setStyleSheet(f"color: {Colors.DARK}; font-weight: bold; font-size: 16px;")
        quick_layout.addWidget(quick_label)
        
        self.quick_customer_combo = QComboBox()
        self.quick_customer_combo.addItem("Select Customer...")
        customers = self.db.get_all_customers()
        for customer in customers:
            self.quick_customer_combo.addItem(f"{customer['name']} (ID: {customer['id']})", customer['id'])
        self.quick_customer_combo.setStyleSheet(f"""
            QComboBox {{
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                background-color: {Colors.CARD_BG};
                min-width: 250px;
            }}
        """)
        quick_layout.addWidget(self.quick_customer_combo)
        
        quick_checkin_btn = ModernButton("Check In", Colors.SUCCESS)
        quick_checkin_btn.clicked.connect(self.quick_check_in)
        quick_layout.addWidget(quick_checkin_btn)
        
        quick_layout.addStretch()
        layout.addWidget(quick_card)
        
        # Filter section
        filter_card = ModernCard()
        filter_layout = QHBoxLayout(filter_card)
        
        # Date filter
        date_label = QLabel("Date:")
        date_label.setStyleSheet(f"color: {Colors.DARK}; font-weight: bold;")
        filter_layout.addWidget(date_label)
        
        self.date_filter = QDateEdit()
        self.date_filter.setDate(QDate.currentDate())
        self.date_filter.setCalendarPopup(True)
        self.date_filter.setStyleSheet(f"""
            QDateEdit {{
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                background-color: {Colors.CARD_BG};
            }}
        """)
        filter_layout.addWidget(self.date_filter)
        
        filter_layout.addStretch()
        
        # Customer filter
        customer_label = QLabel("Customer:")
        customer_label.setStyleSheet(f"color: {Colors.DARK}; font-weight: bold;")
        filter_layout.addWidget(customer_label)
        
        self.customer_filter = QComboBox()
        self.customer_filter.addItem("All Customers")
        for customer in customers:
            self.customer_filter.addItem(f"{customer['name']} (ID: {customer['id']})", customer['id'])
        self.customer_filter.setStyleSheet(self.date_filter.styleSheet())
        filter_layout.addWidget(self.customer_filter)
        
        layout.addWidget(filter_card)
        
        # Attendance table
        table_card = ModernCard()
        table_layout = QVBoxLayout(table_card)
        
        self.attendance_table = QTableWidget()
        self.attendance_table.setColumnCount(5)
        self.attendance_table.setHorizontalHeaderLabels(["ID", "Customer", "Check-in Time", "Check-out Time", "Duration"])
        self.attendance_table.horizontalHeader().setStretchLastSection(True)
        self.attendance_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.attendance_table.setEditTriggers(QTableWidget.NoEditTriggers)
        
        # Style the table
        self.attendance_table.setStyleSheet(f"""
            QTableWidget {{
                border: none;
                gridline-color: #E0E0E0;
                background-color: {Colors.CARD_BG};
                alternate-background-color: #F8F9FA;
            }}
            QTableWidget::item {{
                padding: 10px;
                border-bottom: 1px solid #E0E0E0;
            }}
            QTableWidget::item:selected {{
                background-color: {Colors.PRIMARY};
                color: white;
            }}
            QHeaderView::section {{
                background-color: {Colors.PRIMARY};
                color: white;
                padding: 10px;
                border: none;
                font-weight: bold;
            }}
        """)
        
        table_layout.addWidget(self.attendance_table)
        
        # Action buttons
        button_layout = QHBoxLayout()
        
        checkout_btn = ModernButton("Check Out", Colors.WARNING)
        checkout_btn.clicked.connect(self.check_out)
        button_layout.addWidget(checkout_btn)
        
        delete_btn = ModernButton("Delete", Colors.DANGER)
        delete_btn.clicked.connect(self.delete_attendance)
        button_layout.addWidget(delete_btn)
        
        refresh_btn = ModernButton("Refresh", Colors.ACCENT)
        refresh_btn.clicked.connect(self.load_attendance)
        button_layout.addWidget(refresh_btn)
        
        button_layout.addStretch()
        table_layout.addLayout(button_layout)
        
        layout.addWidget(table_card)
        self.setLayout(layout)
    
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
            self.attendance_table.setItem(row, 2, QTableWidgetItem(record['check_in_time']))
            self.attendance_table.setItem(row, 3, QTableWidgetItem(record['check_out_time'] or 'Active'))
            
            # Calculate duration
            duration = "Active"
            if record['check_out_time']:
                check_in = datetime.strptime(record['check_in_time'], '%Y-%m-%d %H:%M:%S')
                check_out = datetime.strptime(record['check_out_time'], '%Y-%m-%d %H:%M:%S')
                duration = str(check_out - check_in).split('.')[0]
            
            self.attendance_table.setItem(row, 4, QTableWidgetItem(duration))
    
    def check_in(self):
        """Open dialog to check in a customer."""
        dialog = AttendanceDialog(self.db, self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_attendance()
    
    def quick_check_in(self):
        """Quick check-in using the combo box."""
        customer_id = self.quick_customer_combo.currentData()
        if customer_id:
            if self.db.add_attendance(customer_id):
                QMessageBox.information(self, "Success", "Customer checked in successfully")
                self.load_attendance()
            else:
                QMessageBox.warning(self, "Error", "Failed to check in customer")
        else:
            QMessageBox.warning(self, "Warning", "Please select a customer")
    
    def check_out(self):
        """Check out selected customer."""
        selected_row = self.attendance_table.currentRow()
        if selected_row >= 0:
            attendance_id = int(self.attendance_table.item(selected_row, 0).text())
            customer_name = self.attendance_table.item(selected_row, 1).text()
            
            if self.db.check_out_attendance(attendance_id):
                QMessageBox.information(self, "Success", f"{customer_name} checked out successfully")
                self.load_attendance()
            else:
                QMessageBox.warning(self, "Error", "Failed to check out customer")
        else:
            QMessageBox.warning(self, "Warning", "Please select an active attendance record")
    
    def delete_attendance(self):
        """Delete selected attendance record."""
        selected_row = self.attendance_table.currentRow()
        if selected_row >= 0:
            attendance_id = int(self.attendance_table.item(selected_row, 0).text())
            customer_name = self.attendance_table.item(selected_row, 1).text()
            
            reply = QMessageBox.question(self, "Confirm Delete",
                                       f"Are you sure you want to delete attendance record for {customer_name}?",
                                       QMessageBox.Yes | QMessageBox.No)
            
            if reply == QMessageBox.Yes:
                if self.db.delete_attendance(attendance_id):
                    self.load_attendance()
                    QMessageBox.information(self, "Success", "Attendance record deleted successfully")
                else:
                    QMessageBox.warning(self, "Error", "Failed to delete attendance record")
        else:
            QMessageBox.warning(self, "Warning", "Please select an attendance record")

class AttendanceDialog(QDialog):
    """Enhanced dialog for checking in customers."""
    
    def __init__(self, db, parent=None):
        super().__init__(parent)
        self.db = db
        self.setWindowTitle("Check In Customer")
        self.setFixedSize(400, 300)
        self.setStyleSheet(f"background-color: {Colors.LIGHT};")
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the enhanced attendance dialog UI."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Header
        title = QLabel("Customer Check-in")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 24px;
                font-weight: bold;
                margin-bottom: 20px;
            }}
        """)
        layout.addWidget(title)
        
        # Form card
        form_card = ModernCard()
        form_layout = QFormLayout(form_card)
        form_layout.setSpacing(15)
        
        # Customer selection
        self.customer_combo = QComboBox()
        customers = self.db.get_all_customers()
        for customer in customers:
            self.customer_combo.addItem(f"{customer['name']} (ID: {customer['id']})", customer['id'])
        self.customer_combo.setStyleSheet(f"""
            QComboBox {{
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                background-color: {Colors.CARD_BG};
            }}
        """)
        form_layout.addRow("Customer:", self.customer_combo)
        
        layout.addWidget(form_card)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        checkin_btn = ModernButton("Check In", Colors.SUCCESS)
        checkin_btn.clicked.connect(self.check_in_customer)
        button_layout.addWidget(checkin_btn)
        
        cancel_btn = ModernButton("Cancel", Colors.DANGER)
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
    
    def check_in_customer(self):
        """Check in the selected customer."""
        customer_id = self.customer_combo.currentData()
        if customer_id:
            if self.db.add_attendance(customer_id):
                self.accept()
            else:
                QMessageBox.warning(self, "Error", "Failed to check in customer")
        else:
            QMessageBox.warning(self, "Error", "Please select a customer")

class ReportsManager(QWidget):
    """Enhanced reports management widget."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setStyleSheet(f"background-color: {Colors.LIGHT};")
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the enhanced reports management UI."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_card = ModernCard()
        header_layout = QHBoxLayout(header_card)
        
        title = QLabel("Reports & Analytics")
        title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 24px;
                font-weight: bold;
            }}
        """)
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        layout.addWidget(header_card)
        
        # Report selection
        selection_card = ModernCard()
        selection_layout = QGridLayout(selection_card)
        
        # Customer report button
        customer_btn = ModernButton("Customer Report", Colors.PRIMARY)
        customer_btn.clicked.connect(self.generate_customer_report)
        selection_layout.addWidget(customer_btn, 0, 0)
        
        # Revenue report button
        revenue_btn = ModernButton("Revenue Report", Colors.SUCCESS)
        revenue_btn.clicked.connect(self.generate_revenue_report)
        selection_layout.addWidget(revenue_btn, 0, 1)
        
        # Attendance report button
        attendance_btn = ModernButton("Attendance Report", Colors.ACCENT)
        attendance_btn.clicked.connect(self.generate_attendance_report)
        selection_layout.addWidget(attendance_btn, 1, 0)
        
        # Subscription report button
        subscription_btn = ModernButton("Subscription Report", Colors.WARNING)
        subscription_btn.clicked.connect(self.generate_subscription_report)
        selection_layout.addWidget(subscription_btn, 1, 1)
        
        layout.addWidget(selection_card)
        
        # Report display area
        self.report_card = ModernCard()
        self.report_layout = QVBoxLayout(self.report_card)
        
        self.report_title = QLabel("Select a report to generate")
        self.report_title.setAlignment(Qt.AlignCenter)
        self.report_title.setStyleSheet(f"""
            QLabel {{
                color: {Colors.DARK};
                font-size: 18px;
                font-weight: bold;
            }}
        """)
        self.report_layout.addWidget(self.report_title)
        
        self.report_content = QLabel("Click on a report button above to generate a report")
        self.report_content.setAlignment(Qt.AlignCenter)
        self.report_content.setStyleSheet(f"""
            QLabel {{
                color: #666666;
                font-size: 14px;
            }}
        """)
        self.report_layout.addWidget(self.report_content)
        
        layout.addWidget(self.report_card)
        self.setLayout(layout)
    
    def generate_customer_report(self):
        """Generate customer report."""
        customers = self.db.get_all_customers()
        total_customers = len(customers)
        
        # Get subscription status
        active_customers = self.db.get_customer_count()
        expired_subscriptions = self.db.get_expired_subscriptions_count()
        
        report_text = f"""
        <h2 style='color: {Colors.PRIMARY};'>Customer Report</h2>
        <div style='background-color: {Colors.CARD_BG}; padding: 20px; border-radius: 8px;'>
            <h3>Summary</h3>
            <p><strong>Total Customers:</strong> {total_customers}</p>
            <p><strong>Active Subscriptions:</strong> {active_customers}</p>
            <p><strong>Expired Subscriptions:</strong> {expired_subscriptions}</p>
            
            <h3>Customer List</h3>
            <table style='width: 100%; border-collapse: collapse;'>
                <tr style='background-color: {Colors.PRIMARY}; color: white;'>
                    <th style='padding: 10px; text-align: left;'>ID</th>
                    <th style='padding: 10px; text-align: left;'>Name</th>
                    <th style='padding: 10px; text-align: left;'>Phone</th>
                    <th style='padding: 10px; text-align: left;'>Email</th>
                </tr>
        """
        
        for customer in customers:
            report_text += f"""
                <tr style='border-bottom: 1px solid #E0E0E0;'>
                    <td style='padding: 10px;'>{customer['id']}</td>
                    <td style='padding: 10px;'>{customer['name']}</td>
                    <td style='padding: 10px;'>{customer['phone']}</td>
                    <td style='padding: 10px;'>{customer['email'] or 'N/A'}</td>
                </tr>
            """
        
        report_text += """
            </table>
        </div>
        """
        
        self.display_report("Customer Report", report_text)
    
    def generate_revenue_report(self):
        """Generate revenue report."""
        subscriptions = self.db.get_all_subscriptions()
        total_revenue = sum(sub['price'] for sub in subscriptions)
        
        # Calculate monthly revenue
        monthly_revenue = {}
        for sub in subscriptions:
            month = sub['start_date'][:7]  # YYYY-MM
            if month not in monthly_revenue:
                monthly_revenue[month] = 0
            monthly_revenue[month] += sub['price']
        
        report_text = f"""
        <h2 style='color: {Colors.SUCCESS};'>Revenue Report</h2>
        <div style='background-color: {Colors.CARD_BG}; padding: 20px; border-radius: 8px;'>
            <h3>Summary</h3>
            <p><strong>Total Revenue:</strong> ${total_revenue:.2f}</p>
            <p><strong>Total Subscriptions:</strong> {len(subscriptions)}</p>
            <p><strong>Average Revenue per Subscription:</strong> ${total_revenue/len(subscriptions) if subscriptions else 0:.2f}</p>
            
            <h3>Monthly Revenue</h3>
            <table style='width: 100%; border-collapse: collapse;'>
                <tr style='background-color: {Colors.SUCCESS}; color: white;'>
                    <th style='padding: 10px; text-align: left;'>Month</th>
                    <th style='padding: 10px; text-align: left;'>Revenue</th>
                </tr>
        """
        
        for month, revenue in sorted(monthly_revenue.items()):
            report_text += f"""
                <tr style='border-bottom: 1px solid #E0E0E0;'>
                    <td style='padding: 10px;'>{month}</td>
                    <td style='padding: 10px;'>${revenue:.2f}</td>
                </tr>
            """
        
        report_text += """
            </table>
        </div>
        """
        
        self.display_report("Revenue Report", report_text)
    
    def generate_attendance_report(self):
        """Generate attendance report."""
        attendance = self.db.get_attendance_records()
        total_attendance = len(attendance)
        
        # Calculate average duration
        total_duration = 0
        completed_sessions = 0
        
        for record in attendance:
            if record['check_out_time']:
                check_in = datetime.strptime(record['check_in_time'], '%Y-%m-%d %H:%M:%S')
                check_out = datetime.strptime(record['check_out_time'], '%Y-%m-%d %H:%M:%S')
                duration = (check_out - check_in).total_seconds() / 3600  # hours
                total_duration += duration
                completed_sessions += 1
        
        avg_duration = total_duration / completed_sessions if completed_sessions > 0 else 0
        
        report_text = f"""
        <h2 style='color: {Colors.ACCENT};'>Attendance Report</h2>
        <div style='background-color: {Colors.CARD_BG}; padding: 20px; border-radius: 8px;'>
            <h3>Summary</h3>
            <p><strong>Total Attendance Records:</strong> {total_attendance}</p>
            <p><strong>Completed Sessions:</strong> {completed_sessions}</p>
            <p><strong>Average Session Duration:</strong> {avg_duration:.1f} hours</p>
            <p><strong>Active Sessions:</strong> {total_attendance - completed_sessions}</p>
            
            <h3>Recent Attendance</h3>
            <table style='width: 100%; border-collapse: collapse;'>
                <tr style='background-color: {Colors.ACCENT}; color: white;'>
                    <th style='padding: 10px; text-align: left;'>Customer</th>
                    <th style='padding: 10px; text-align: left;'>Check-in</th>
                    <th style='padding: 10px; text-align: left;'>Check-out</th>
                    <th style='padding: 10px; text-align: left;'>Duration</th>
                </tr>
        """
        
        # Show last 10 attendance records
        for record in attendance[:10]:
            duration = "Active"
            if record['check_out_time']:
                check_in = datetime.strptime(record['check_in_time'], '%Y-%m-%d %H:%M:%S')
                check_out = datetime.strptime(record['check_out_time'], '%Y-%m-%d %H:%M:%S')
                duration = str(check_out - check_in).split('.')[0]
            
            report_text += f"""
                <tr style='border-bottom: 1px solid #E0E0E0;'>
                    <td style='padding: 10px;'>{record['customer_name']}</td>
                    <td style='padding: 10px;'>{record['check_in_time']}</td>
                    <td style='padding: 10px;'>{record['check_out_time'] or 'Active'}</td>
                    <td style='padding: 10px;'>{duration}</td>
                </tr>
            """
        
        report_text += """
            </table>
        </div>
        """
        
        self.display_report("Attendance Report", report_text)
    
    def generate_subscription_report(self):
        """Generate subscription report."""
        subscriptions = self.db.get_all_subscriptions()
        total_subscriptions = len(subscriptions)
        
        # Count by type
        type_counts = {}
        for sub in subscriptions:
            sub_type = sub['subscription_type']
            if sub_type not in type_counts:
                type_counts[sub_type] = 0
            type_counts[sub_type] += 1
        
        # Count by status
        status_counts = {'Active': 0, 'Expired': 0, 'Expiring Soon': 0}
        for sub in subscriptions:
            status = sub['status']
            if status in status_counts:
                status_counts[status] += 1
        
        report_text = f"""
        <h2 style='color: {Colors.WARNING};'>Subscription Report</h2>
        <div style='background-color: {Colors.CARD_BG}; padding: 20px; border-radius: 8px;'>
            <h3>Summary</h3>
            <p><strong>Total Subscriptions:</strong> {total_subscriptions}</p>
            
            <h3>Subscription Types</h3>
            <table style='width: 100%; border-collapse: collapse;'>
                <tr style='background-color: {Colors.WARNING}; color: white;'>
                    <th style='padding: 10px; text-align: left;'>Type</th>
                    <th style='padding: 10px; text-align: left;'>Count</th>
                </tr>
        """
        
        for sub_type, count in type_counts.items():
            report_text += f"""
                <tr style='border-bottom: 1px solid #E0E0E0;'>
                    <td style='padding: 10px;'>{sub_type}</td>
                    <td style='padding: 10px;'>{count}</td>
                </tr>
            """
        
        report_text += f"""
            </table>
            
            <h3>Subscription Status</h3>
            <table style='width: 100%; border-collapse: collapse;'>
                <tr style='background-color: {Colors.WARNING}; color: white;'>
                    <th style='padding: 10px; text-align: left;'>Status</th>
                    <th style='padding: 10px; text-align: left;'>Count</th>
                </tr>
                <tr style='border-bottom: 1px solid #E0E0E0;'>
                    <td style='padding: 10px;'>Active</td>
                    <td style='padding: 10px;'>{status_counts['Active']}</td>
                </tr>
                <tr style='border-bottom: 1px solid #E0E0E0;'>
                    <td style='padding: 10px;'>Expired</td>
                    <td style='padding: 10px;'>{status_counts['Expired']}</td>
                </tr>
                <tr style='border-bottom: 1px solid #E0E0E0;'>
                    <td style='padding: 10px;'>Expiring Soon</td>
                    <td style='padding: 10px;'>{status_counts['Expiring Soon']}</td>
                </tr>
            </table>
        </div>
        """
        
        self.display_report("Subscription Report", report_text)
    
    def display_report(self, title, content):
        """Display the generated report."""
        self.report_title.setText(title)
        self.report_content.setText(content)
        self.report_content.setTextFormat(Qt.RichText)
        self.report_content.setWordWrap(True)

class GymManagementSystem(QMainWindow):
    """Enhanced Gym Management System main window."""
    
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setWindowTitle("Gym Management System - Enhanced Edition")
        self.setGeometry(100, 100, 1200, 800)
        self.setStyleSheet(f"background-color: {Colors.LIGHT};")
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the enhanced main window UI."""
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Create tab widget
        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet(f"""
            QTabWidget::pane {{
                border: none;
                background-color: {Colors.LIGHT};
            }}
            QTabBar::tab {{
                background-color: {Colors.CARD_BG};
                color: {Colors.DARK};
                padding: 12px 24px;
                margin-right: 2px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-weight: bold;
            }}
            QTabBar::tab:selected {{
                background-color: {Colors.PRIMARY};
                color: white;
            }}
            QTabBar::tab:hover {{
                background-color: {Colors.PRIMARY};
                color: white;
            }}
        """)
        
        # Create tabs
        self.dashboard = Dashboard(self.db)
        self.customer_manager = CustomerManager(self.db)
        self.trainer_manager = TrainerManager(self.db)
        self.subscription_manager = SubscriptionManager(self.db)
        self.attendance_manager = AttendanceManager(self.db)
        self.reports_manager = ReportsManager(self.db)
        
        # Add tabs
        self.tab_widget.addTab(self.dashboard, "Dashboard")
        self.tab_widget.addTab(self.customer_manager, "Customers")
        self.tab_widget.addTab(self.trainer_manager, "Trainers")
        self.tab_widget.addTab(self.subscription_manager, "Subscriptions")
        self.tab_widget.addTab(self.attendance_manager, "Attendance")
        self.tab_widget.addTab(self.reports_manager, "Reports")
        
        main_layout.addWidget(self.tab_widget)
        
        # Create status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.setStyleSheet(f"""
            QStatusBar {{
                background-color: {Colors.DARK};
                color: white;
                font-size: 12px;
            }}
        """)
        self.status_bar.showMessage("Ready - Gym Management System v2.0 Enhanced Edition")
        
        # Create menu bar
        self.create_menu_bar()
    
    def create_menu_bar(self):
        """Create the menu bar."""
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
    
    def show_about(self):
        """Show about dialog."""
        QMessageBox.about(self, "About Gym Management System",
                         "Gym Management System v2.0 Enhanced Edition\n\n"
                         "A comprehensive desktop application for managing gym operations.\n\n"
                         "Features:\n"
                         "• Customer Management\n"
                         "• Trainer Management\n"
                         "• Subscription Management\n"
                         "• Attendance Tracking\n"
                         "• Reports & Analytics\n\n"
                         "Built with PyQt5 and SQLite")

def main():
    """Main function to run the application."""
    # Initialize database
    db = Database()
    
    # Create application
    app = QApplication(sys.argv)
    app.setStyle('Fusion')  # Modern look
    
    # Set application-wide font
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    # Show login screen
    login = LoginScreen(db)
    if login.exec_() == QDialog.Accepted:
        # Login successful, show main window
        window = GymManagementSystem(db)
        window.show()
        sys.exit(app.exec_())
    else:
        # Login failed or cancelled
        sys.exit(0)

if __name__ == "__main__":
    main()