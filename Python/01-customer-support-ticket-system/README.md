# Customer Support Ticket Management System

## Project Overview

A Python-based Customer Support Ticket Management System designed to manage customer complaints and support requests efficiently.

This application allows users to create, track, search, filter, and update customer support tickets. It also provides ticket statistics and permanent data storage using JSON.

## Business Problem

Companies receive multiple customer support requests every day. Managing these requests manually can be time-consuming and difficult to track.

This application provides a simple and organized solution to manage customer support tickets, monitor their status, and track priorities.

## Features

- Create customer support tickets.
- Generate unique Ticket IDs automatically.
- Assign ticket priorities (High, Medium, Low).
- View all support tickets.
- Search tickets by Ticket ID.
- Update ticket status (Open, In Progress, Resolved).
- Filter tickets by priority.
- Filter tickets by status.
- Display ticket statistics dashboard.
- Calculate total tickets.
- View ticket counts by status and priority.
- Store ticket data permanently using JSON.
- Load previously saved tickets when the application restarts.
- Validate user inputs.
- Handle JSON and file-related errors.

## Technologies Used

- Python
- Lists and Dictionaries
- Functions
- Conditional Statements and Loops
- JSON
- File Handling
- Exception Handling
- Input Validation

## Project Structure

```text
01-customer-support-ticket-system/
│
├── main.py
├── README.md
│
└── data/
    └── tickets.json
```

## How to Run

1. Clone or download this repository.
2. Open the project directory.
3. Make sure Python is installed.
4. Run the application using:

```bash
python main.py
```

## Application Menu

```text
1. Create Ticket
2. View Tickets
3. Search Ticket by ID
4. Update Ticket Status
5. Filter Tickets
6. Ticket Statistics Dashboard
7. Exit
```

## Sample Ticket Data

```json
{
    "ticket_id": 1,
    "customer_name": "Rahul",
    "issue": "Payment failed",
    "priority": "High",
    "status": "Open"
}
```

## Ticket Statistics Dashboard

The application provides a summary of support tickets, including:

- Total number of tickets.
- Open tickets.
- In Progress tickets.
- Resolved tickets.
- High priority tickets.
- Medium priority tickets.
- Low priority tickets.

## Python Concepts Demonstrated

- Functions and modular programming.
- Lists and dictionaries.
- CRUD operations.
- Conditional statements and loops.
- JSON serialization and deserialization.
- Persistent data storage.
- Automatic ID generation.
- Input validation.
- Exception handling.
- Data filtering and aggregation.

## Future Enhancements

- Database integration using SQLite or PostgreSQL.
- REST API development using FastAPI.
- User authentication and role-based access.
- Graphical user interface.
- Advanced ticket reporting and analytics.

## Project Goals

To demonstrate practical Python programming, data management, problem-solving, and software development skills by building a real-world customer support management application.

## Author

Developed as a Python portfolio project to demonstrate practical programming skills and real-world application development.
