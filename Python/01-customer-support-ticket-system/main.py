
# Customer Support Ticket Management System

tickets = []

def create_ticket():
    print("\n--- Create New Support Ticket ---")

    customer_name = input("Enter customer name: ")
    issue = input("Enter customer issue: ")

    ticket_id = len(tickets) + 1

    ticket = {
        "ticket_id": ticket_id,
        "customer_name": customer_name,
        "issue": issue,
        "status": "Open"
    }

    tickets.append(ticket)

    print("\nTicket created successfully!")
    print("Ticket ID:", ticket_id)


def view_tickets():
    print("\n--- All Support Tickets ---")

    if not tickets:
        print("No tickets available.")
        return

    for ticket in tickets:
        print("\nTicket ID:", ticket["ticket_id"])
        print("Customer:", ticket["customer_name"])
        print("Issue:", ticket["issue"])
        print("Status:", ticket["status"])


def main():
    while True:
        print("\n===== Customer Support System =====")
        print("1. Create Ticket")
        print("2. View Tickets")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_ticket()

        elif choice == "2":
            view_tickets()

        elif choice == "3":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
