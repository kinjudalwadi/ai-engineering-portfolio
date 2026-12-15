
# Customer Support Ticket Management System

import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "tickets.json")

def load_tickets():
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as file:
                return json.load(file)

        return []

    except json.JSONDecodeError:
        print("Error: tickets.json contains invalid JSON data.")
        return []

    except OSError:
        print("Error: Unable to read tickets.json file.")
        return []


def save_tickets():
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(tickets, file, indent=4)

    except OSError:
        print("Error: Unable to save tickets to JSON file.")
tickets = load_tickets()


def create_ticket():
    print("\n--- Create New Support Ticket ---")

    customer_name = input("Enter Customer Name: ").strip()

    if not customer_name:
        print("Customer name cannot be empty.")
        return

    issue = input("Enter Issue: ").strip()

    if not issue:
        print("Issue description cannot be empty.")
        return

    print("\nSelect Ticket Priority:")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    priority_choice = input("Enter priority (1-3): ")

    if priority_choice == "1":
        priority = "High"
    elif priority_choice == "2":
        priority = "Medium"
    elif priority_choice == "3":
        priority = "Low"
    else:
        print("Invalid priority. Defaulting to Medium.")
        priority = "Medium"

    ticket_id = max(
        (ticket["ticket_id"] for ticket in tickets),
        default=0
    ) + 1

    ticket = {
        "ticket_id": ticket_id,
        "customer_name": customer_name,
        "issue": issue,
        "priority": priority,
        "status": "Open"
    }

    tickets.append(ticket)
    save_tickets()
    print("\nTicket created successfully!")
    print("Ticket ID:", ticket_id)
    print("Priority:", priority)



def view_tickets():
    print("\n--- All Support Tickets ---")

    if not tickets:
        print("No tickets available.")
        return

    for ticket in tickets:
        print("\nTicket ID:", ticket["ticket_id"])
        print("Customer:", ticket["customer_name"])
        print("Issue:", ticket["issue"])
        print("Priority:", ticket["priority"])
        print("Status:", ticket["status"])


def search_ticket():
    print("\n--- Search Support Ticket ---")

    search_id = input("Enter Ticket ID: ")

    if not search_id.isdigit():
        print("Invalid Ticket ID. Please enter numbers only.")
        return

    search_id = int(search_id)

    for ticket in tickets:
        if ticket["ticket_id"] == search_id:
            print("\nTicket Found!")
            print("Ticket ID:", ticket["ticket_id"])
            print("Customer:", ticket["customer_name"])
            print("Issue:", ticket["issue"])
            print("Priority:", ticket["priority"])
            print("Status:", ticket["status"])
            return

    print("Ticket not found.")

def update_ticket_status():
    print("\n--- Update Ticket Status ---")

    ticket_id = input("Enter Ticket ID: ")

    if not ticket_id.isdigit():
        print("Invalid Ticket ID. Please enter numbers only.")
        return

    ticket_id = int(ticket_id)
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:

            print("\nCurrent Status:", ticket["status"])

            print("\nSelect New Status:")
            print("1. Open")
            print("2. In Progress")
            print("3. Resolved")

            choice = input("Enter your choice: ")

            if choice == "1":
                ticket["status"] = "Open"
            elif choice == "2":
                ticket["status"] = "In Progress"
            elif choice == "3":
                ticket["status"] = "Resolved"
            else:
                print("Invalid status selection.")
                return

            print("\nTicket status updated successfully!")
            print("New Status:", ticket["status"])
            save_tickets()
            return

    print("Ticket not found.")

def filter_tickets():
    print("\n--- Filter Support Tickets ---")

    print("1. Filter by Priority")
    print("2. Filter by Status")

    choice = input("Enter your choice: ")

    if choice == "1":
        value = input("Enter Priority (High/Medium/Low): ").strip().title()
        if value not in ["High", "Medium", "Low"]:
            print("Invalid priority. Please enter High, Medium, or Low.")
            return
        filtered_tickets = [
            ticket for ticket in tickets
            if ticket["priority"] == value
        ]

    elif choice == "2":
        value = input("Enter Status (Open/In Progress/Resolved): ").strip().title()

        if value.lower() == "in progress":
            value = "In Progress"

        if value not in ["Open", "In Progress", "Resolved"]:
            print("Invalid status. Please enter Open, In Progress, or Resolved.")
            return

        filtered_tickets = [
            ticket for ticket in tickets
            if ticket["status"] == value
        ]

    else:
        print("Invalid choice.")
        return

    if not filtered_tickets:
        print("No matching tickets found.")
        return

    for ticket in filtered_tickets:
        print("\nTicket ID:", ticket["ticket_id"])
        print("Customer:", ticket["customer_name"])
        print("Issue:", ticket["issue"])
        print("Priority:", ticket["priority"])
        print("Status:", ticket["status"])

def ticket_statistics():
    print("\n--- Ticket Statistics Dashboard ---")

    total = len(tickets)

    open_count = sum(1 for ticket in tickets if ticket["status"] == "Open")
    progress_count = sum(1 for ticket in tickets if ticket["status"] == "In Progress")
    resolved_count = sum(1 for ticket in tickets if ticket["status"] == "Resolved")

    high_count = sum(1 for ticket in tickets if ticket["priority"] == "High")
    medium_count = sum(1 for ticket in tickets if ticket["priority"] == "Medium")
    low_count = sum(1 for ticket in tickets if ticket["priority"] == "Low")

    print("\nTotal Tickets:", total)

    print("\nTickets by Status:")
    print("Open:", open_count)
    print("In Progress:", progress_count)
    print("Resolved:", resolved_count)

    print("\nTickets by Priority:")
    print("High:", high_count)
    print("Medium:", medium_count)
    print("Low:", low_count)

def main():
    while True:
        print("1. Create Ticket")
        print("2. View Tickets")
        print("3. Search Ticket by ID")
        print("4. Update Ticket Status")
        print("5. Filter Tickets")
        print("6. Ticket Statistics Dashboard")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_ticket()

        elif choice == "2":
            view_tickets()

        elif choice == "3":
            search_ticket()

        elif choice == "4":
            update_ticket_status() 

        elif choice == "5":
            filter_tickets()    

        elif choice == "6":
            ticket_statistics()

        elif choice == "7":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
