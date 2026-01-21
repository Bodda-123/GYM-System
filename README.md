# Gym Management System

A comprehensive desktop application for managing gym operations using PyQt5 and SQLite.

## Features

### 1. Login System
- Simple and secure login screen
- Default credentials: username: `admin`, password: `admin123`

### 2. Dashboard
- Real-time statistics display
- Active customers count
- Expired subscriptions count
- Interactive chart showing new subscriptions over the last 30 days

### 3. Customer Management
- Add new customers with name, phone, and email
- Edit existing customer information
- Delete customers (with cascade deletion of related records)
- Search customers by name or phone number
- View all customers in a organized table

### 4. Trainer Management
- Add new trainers with name, specialty, phone, and email
- Edit trainer information
- Delete trainers
- View all trainers in a organized table

### 5. Subscription Management
- Add new subscriptions with different package options (1, 3, or 12 months)
- Auto-calculate end dates based on package duration
- Renew existing subscriptions
- Automatic notifications for subscriptions expiring within 3 days
- View all subscriptions with customer and package details

### 6. Attendance Tracking
- Select customers from a dropdown list
- One-click check-in with automatic date/time recording
- View recent attendance records
- Track customer visit patterns

### 7. Reports
- Generate expired subscriptions report
- Create monthly payments reports with revenue calculations
- Export reports to PDF and Excel (placeholder functionality)
- Interactive report viewing in table format

## Technology Stack

- **GUI Framework**: PyQt5
- **Database**: SQLite
- **Charts**: Matplotlib
- **Language**: Python 3.7+

## Installation

1. Clone or download the project files
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```bash
   python app.py
   ```

2. Login with the default credentials:
   - Username: `admin`
   - Password: `admin123`

3. Navigate through different tabs to access various features:
   - **Dashboard**: View system statistics and charts
   - **Customers**: Manage customer information
   - **Trainers**: Manage trainer information
   - **Subscriptions**: Handle customer subscriptions
   - **Attendance**: Track customer visits
   - **Reports**: Generate and export reports

## Database Structure

The application uses SQLite with the following tables:

- **users**: User authentication
- **customers**: Customer information
- **trainers**: Trainer information
- **packages**: Subscription packages
- **subscriptions**: Customer subscriptions
- **attendance**: Attendance records

## Project Structure

```
gym-management-system/
├── app.py              # Main application file with all UI components
├── db.py               # Database operations and connection management
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## Key Features Implementation

### MVC-like Architecture
- **Model**: Database operations in `db.py`
- **View**: PyQt5 widgets and dialogs
- **Controller**: Logic handling in each manager class

### Modular Design
- Separate classes for each major functionality
- Reusable dialog components
- Clean separation of concerns

### User Experience
- Intuitive tabbed interface
- Real-time data updates
- Interactive charts and tables
- Form validation and error handling
- Confirmation dialogs for destructive actions

## Customization

### Adding New Features
1. Extend the `Database` class in `db.py` with new methods
2. Create new widget classes in `app.py`
3. Add tabs to the main window as needed

### Styling
The application uses PyQt5's built-in styling. You can customize the appearance by:
- Modifying the `setStyleSheet()` calls
- Using Qt Designer for complex UI layouts
- Implementing custom stylesheets

## Notes

- The database file (`gym_management.db`) will be created automatically on first run
- All data is persisted in the SQLite database
- The application includes sample data (default user and subscription packages)
- PDF and Excel export functionality is implemented as placeholders and can be extended with libraries like ReportLab and pandas/openpyxl

## License

This project is open source and available under the MIT License.