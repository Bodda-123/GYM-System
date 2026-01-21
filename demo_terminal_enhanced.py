#!/usr/bin/env python3
"""
Demo of Enhanced Gym Management System - Terminal Version
Shows the colorful UI without requiring user input
"""

import sys
import os
from datetime import datetime, timedelta
import sqlite3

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

def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title):
    """Print a styled header."""
    print(f"\n{Colors.BG_BRIGHT_BLUE}{Colors.WHITE}{Colors.BOLD}")
    print("=" * 60)
    print(f"  {title.center(56)}")
    print("=" * 60)
    print(f"{Colors.RESET}")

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

def print_stat_card(title, value, color=Colors.PRIMARY):
    """Print a statistics card."""
    print(f"{Colors.BG_WHITE}{Colors.BLACK}")
    print("┌" + "─" * 20 + "┐")
    print(f"│ {Colors.BOLD}{title}{Colors.RESET}{Colors.BG_WHITE}{Colors.BLACK} │")
    print("├" + "─" * 20 + "┤")
    print(f"│ {color}{Colors.BOLD}{str(value).center(18)}{Colors.RESET}{Colors.BG_WHITE}{Colors.BLACK} │")
    print("└" + "─" * 20 + "┘")
    print(f"{Colors.RESET}")

def print_demo():
    """Print a demo of the enhanced UI."""
    clear_screen()
    
    # Welcome Screen
    print_header("GYM MANAGEMENT SYSTEM - ENHANCED EDITION")
    
    print(f"\n{Colors.BG_BRIGHT_WHITE}{Colors.BLACK}")
    print("┌" + "─" * 58 + "┐")
    print("│" + " ".center(58) + "│")
    print(f"│ {Colors.BOLD}GYM PRO{Colors.RESET}{Colors.BG_BRIGHT_WHITE}{Colors.BLACK} │")
    print(f"│ {Colors.BOLD}Management System{Colors.RESET}{Colors.BG_BRIGHT_WHITE}{Colors.BLACK} │")
    print("│" + " ".center(58) + "│")
    print("└" + "─" * 58 + "┘")
    print(f"{Colors.RESET}")
    
    print(f"\n{Colors.BRIGHT_CYAN}═══════════════════════════════════════════════════{Colors.RESET}")
    
    print(f"\n{Colors.BOLD}{Colors.PRIMARY}Features of Enhanced Edition:{Colors.RESET}")
    print(f"{Colors.SUCCESS}✓{Colors.RESET} Modern Color Scheme with Beautiful Colors")
    print(f"{Colors.SUCCESS}✓{Colors.RESET} Card-based Layout with Shadows and Borders")
    print(f"{Colors.SUCCESS}✓{Colors.RESET} Interactive Elements with Hover Effects")
    print(f"{Colors.SUCCESS}✓{Colors.RESET} Professional Typography and Spacing")
    print(f"{Colors.SUCCESS}✓{Colors.RESET} Enhanced Dashboard with 6 Statistics Cards")
    print(f"{Colors.SUCCESS}✓{Colors.RESET} Modern Tables with Color-coded Status")
    print(f"{Colors.SUCCESS}✓{Colors.RESET} ASCII Charts and Visualizations")
    print(f"{Colors.SUCCESS}✓{Colors.RESET} Comprehensive Reports with HTML Formatting")
    
    input(f"\n{Colors.CYAN}Press Enter to see Dashboard Demo...{Colors.RESET}")
    
    # Dashboard Demo
    clear_screen()
    print_header("DASHBOARD DEMO")
    
    # Sample statistics
    customer_count = 10
    expired_count = 2
    new_subscriptions = 5
    trainers_count = 5
    today_attendance = 3
    estimated_revenue = 250
    
    print(f"\n{Colors.BOLD}{Colors.PRIMARY}Statistics Overview{Colors.RESET}")
    print(f"{Colors.CYAN}═══════════════════════════════════════════════════{Colors.RESET}")
    
    # Row 1
    print(f"\n")
    print("  ", end="")
    print_stat_card("Active Customers", customer_count, Colors.SUCCESS)
    print("  ", end="")
    print_stat_card("Expired Subscriptions", expired_count, Colors.DANGER)
    print("  ", end="")
    print_stat_card("New Subscriptions", new_subscriptions, Colors.ACCENT)
    
    # Row 2
    print(f"\n")
    print("  ", end="")
    print_stat_card("Monthly Revenue", f"${estimated_revenue}", Colors.SECONDARY)
    print("  ", end="")
    print_stat_card("Active Trainers", trainers_count, Colors.PRIMARY)
    print("  ", end="")
    print_stat_card("Today's Attendance", today_attendance, Colors.WARNING)
    
    # ASCII Chart Demo
    print(f"\n{Colors.BOLD}{Colors.PRIMARY}New Subscriptions Trend (Last 30 Days){Colors.RESET}")
    print(f"{Colors.CYAN}═══════════════════════════════════════════════════{Colors.RESET}")
    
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
    
    input(f"\n{Colors.CYAN}Press Enter to see Customer Management Demo...{Colors.RESET}")
    
    # Customer Management Demo
    clear_screen()
    print_header("CUSTOMER MANAGEMENT DEMO")
    
    print(f"\n{Colors.BOLD}{Colors.PRIMARY}Customer List{Colors.RESET}")
    print(f"{Colors.CYAN}ID    Name                  Phone         Email{Colors.RESET}")
    print(f"{Colors.CYAN}─" * 60 + f"{Colors.RESET}")
    
    sample_customers = [
        (1, "Alice Johnson", "555-0201", "alice.johnson@email.com"),
        (2, "Bob Smith", "555-0202", "bob.smith@email.com"),
        (3, "Carol Williams", "555-0203", "carol.williams@email.com"),
        (4, "David Brown", "555-0204", "david.brown@email.com"),
        (5, "Emma Davis", "555-0205", "emma.davis@email.com")
    ]
    
    for customer in sample_customers:
        cust_id, name, phone, email = customer
        name = name[:20].ljust(20)
        phone = phone[:13].ljust(13)
        email = email[:20].ljust(20)
        print(f"{Colors.BRIGHT_WHITE}{cust_id: <5}{Colors.RESET} {name} {phone} {email}")
    
    print(f"\n{Colors.BOLD}{Colors.PRIMARY}Options:{Colors.RESET}")
    print(f"  {Colors.PRIMARY}1.{Colors.RESET} Add Customer")
    print(f"  {Colors.PRIMARY}2.{Colors.RESET} Edit Customer")
    print(f"  {Colors.PRIMARY}3.{Colors.RESET} Delete Customer")
    print(f"  {Colors.PRIMARY}4.{Colors.RESET} Search Customers")
    print(f"  {Colors.PRIMARY}5.{Colors.RESET} Back to Main Menu")
    print(f"\n  {Colors.DANGER}0.{Colors.RESET} Exit")
    
    input(f"\n{Colors.CYAN}Press Enter to see Reports Demo...{Colors.RESET}")
    
    # Reports Demo
    clear_screen()
    print_header("REPORTS & ANALYTICS DEMO")
    
    # Customer Report
    print_card("Customer Report", f"""
{Colors.BOLD}Total Customers:{Colors.RESET} 10
{Colors.BOLD}Active Subscriptions:{Colors.RESET} 8
{Colors.BOLD}Expired Subscriptions:{Colors.RESET} 2
""")
    
    # Revenue Report
    print_card("Revenue Report", f"""
{Colors.BOLD}Total Revenue:${Colors.RESET} 1250.00
{Colors.BOLD}Total Subscriptions:{Colors.RESET} 15
{Colors.BOLD}Average Revenue per Subscription:${Colors.RESET} 83.33
{Colors.BOLD}New Subscriptions (30 days):{Colors.RESET} 5
""")
    
    # Attendance Report
    print_card("Attendance Report", f"""
{Colors.BOLD}Total Attendance Records:{Colors.RESET} 25
{Colors.BOLD}Today's Attendance:{Colors.RESET} 3
{Colors.BOLD}Completed Sessions:{Colors.RESET} 20
{Colors.BOLD}Active Sessions:{Colors.RESET} 5
""")
    
    print(f"\n{Colors.BOLD}{Colors.PRIMARY}Color Scheme Used in Enhanced Edition:{Colors.RESET}")
    print(f"{Colors.SUCCESS}■{Colors.RESET} Success Green (Active items)")
    print(f"{Colors.DANGER}■{Colors.RESET} Danger Red (Expired/Deleted items)")
    print(f"{Colors.WARNING}■{Colors.RESET} Warning Yellow (Expiring Soon)")
    print(f"{Colors.PRIMARY}■{Colors.RESET} Primary Blue (Headers/Navigation)")
    print(f"{Colors.SECONDARY}■{Colors.RESET} Secondary Purple (Revenue/Stats)")
    print(f"{Colors.ACCENT}■{Colors.RESET} Accent Orange (Actions/Highlights)")
    print(f"{Colors.CYAN}■{Colors.RESET} Cyan (Information/Links)")
    
    print(f"\n{Colors.BG_BRIGHT_GREEN}{Colors.BLACK}{Colors.BOLD}")
    print("🎉 ENHANCED EDITION FEATURES:")
    print("✓ Beautiful Colors and Shapes")
    print("✓ Modern Card-based UI")
    print("✓ Professional Typography")
    print("✓ Interactive Elements")
    print("✓ Comprehensive Dashboard")
    print("✓ Enhanced Reports")
    print("✓ ASCII Charts & Visualizations")
    print("=" * 60)
    print(f"{Colors.RESET}")
    
    print(f"\n{Colors.CYAN}This demo shows the enhanced UI/UX design with colors and shapes!{Colors.RESET}")
    print(f"{Colors.YELLOW}Run the full application with: python3 app_terminal_enhanced.py{Colors.RESET}")
    print(f"{Colors.GREEN}Login credentials: admin / admin123{Colors.RESET}")

if __name__ == "__main__":
    print_demo()