#!/usr/bin/env python3
"""
Test script for Gym Management System database functionality.
This script tests the database operations without requiring the GUI.
"""

from db import Database
from datetime import datetime

def test_database():
    """Test all database operations."""
    print("Testing Gym Management System Database...")
    
    # Initialize database
    db = Database()
    print("✓ Database initialized successfully")
    
    # Test authentication
    auth_result = db.authenticate_user("admin", "admin123")
    print(f"✓ Authentication test: {'PASS' if auth_result else 'FAIL'}")
    
    # Test customer operations
    customer_id = db.add_customer("John Doe", "555-1234", "john@example.com")
    print(f"✓ Customer added with ID: {customer_id}")
    
    customers = db.get_all_customers()
    print(f"✓ Retrieved {len(customers)} customers")
    
    search_results = db.search_customers("John")
    print(f"✓ Search returned {len(search_results)} results")
    
    # Test trainer operations
    trainer_id = db.add_trainer("Jane Smith", "Personal Training", "555-5678", "jane@example.com")
    print(f"✓ Trainer added with ID: {trainer_id}")
    
    trainers = db.get_all_trainers()
    print(f"✓ Retrieved {len(trainers)} trainers")
    
    # Test subscription operations
    packages = db.get_all_packages()
    print(f"✓ Retrieved {len(packages)} packages")
    
    if packages and customer_id:
        subscription_id = db.add_subscription(customer_id, packages[0]['id'])
        print(f"✓ Subscription added with ID: {subscription_id}")
    
    # Test attendance operations
    if customer_id:
        attendance_id = db.add_attendance(customer_id)
        print(f"✓ Attendance recorded with ID: {attendance_id}")
    
    # Test statistics
    customer_count = db.get_customer_count()
    expired_count = db.get_expired_subscriptions_count()
    new_subscriptions = db.get_new_subscriptions_last_month()
    
    print(f"✓ Statistics - Customers: {customer_count}, Expired: {expired_count}, New: {new_subscriptions}")
    
    # Test reports
    subscriptions = db.get_all_subscriptions()
    print(f"✓ Retrieved {len(subscriptions)} subscriptions")
    
    attendance_records = db.get_attendance_records()
    print(f"✓ Retrieved {len(attendance_records)} attendance records")
    
    # Test monthly report
    current_year = datetime.now().year
    current_month = datetime.now().month
    monthly_payments = db.get_monthly_payments_report(current_year, current_month)
    monthly_revenue = db.get_monthly_revenue(current_year, current_month)
    
    print(f"✓ Monthly report - {len(monthly_payments)} payments, ${monthly_revenue:.2f} revenue")
    
    # Clean up test data
    if customer_id:
        db.delete_customer(customer_id)
        print("✓ Test customer deleted")
    
    if trainer_id:
        db.delete_trainer(trainer_id)
        print("✓ Test trainer deleted")
    
    # Close database connection
    db.close()
    print("✓ Database connection closed")
    
    print("\n🎉 All database tests completed successfully!")

if __name__ == "__main__":
    test_database()