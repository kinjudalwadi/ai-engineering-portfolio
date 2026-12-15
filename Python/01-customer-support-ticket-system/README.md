# Customer Support Ticket Management System

## Project Overview
A Python-based Customer Support Ticket Management System designed to manage customer complaints and support requests efficiently.

## Business Problem
Companies receive multiple customer support requests every day. Managing these requests manually can be time-consuming and difficult to track.

This application provides a simple way to create, track, search, and update customer support tickets.

## Features
- Create customer support tickets
- Generate unique ticket IDs automatically
- Assign ticket priorities (High, Medium, Low)
- View all support tickets
- Search tickets by ID
- Update ticket status (Open, In Progress, Resolved)
- Store ticket data permanently using JSON
- Load previously saved tickets when the application restarts
- Validate user inputs
- Handle file and JSON errors

## Technologies Used
- Python
- Lists and Dictionaries
- Functions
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
└── data/
    └── tickets.json
```

## How to Run

Run the application using:

```bash
python main.py
```

## Application Menu

1. Create Ticket
2. View Tickets
3. Search Ticket by ID
4. Update Ticket Status
5. Exit

## Project Goals
To demonstrate practical Python programming skills by solving a real-world customer support management problem.

## Future Enhancements
- Database integration
- REST API development using FastAPI
- User authentication
- Ticket filtering and reporting
