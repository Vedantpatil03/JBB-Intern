
import csv
import random
from pathlib import Path


# Support ticket categories and related issues
TICKET_ISSUES = {
    "Technical": [
        "Application crashes frequently",
        "Website loading slowly",
        "Unable to upload files",
        "Server error occurred",
        "Application not responding"
    ],
    "Authentication": [
        "Unable to log in",
        "Password reset not working",
        "Account locked",
        "OTP not received",
        "Invalid login credentials"
    ],
    "Billing": [
        "Payment failed",
        "Incorrect invoice amount",
        "Refund not received",
        "Duplicate payment charged",
        "Subscription renewal failed"
    ],
    "Account": [
        "Unable to update profile",
        "Email address change failed",
        "Account settings not saved",
        "Unable to delete account",
        "Profile picture not updating"
    ],
    "Network": [
        "Internet connection unstable",
        "Connection timed out",
        "VPN connection failed",
        "Unable to connect to server",
        "Network authentication failed"
    ]
}

URGENCY_LEVELS = ["Low", "Medium", "High"]

STATUS_OPTIONS = ["Open", "In Progress", "Resolved"]

DATA_DIR = Path(__file__).resolve().parent / "data"
CSV_FILE = DATA_DIR / "support_tickets.csv"


def generate_tickets(num_tickets=50):
    """Generate fictional support tickets."""

    tickets = []

    for i in range(1, num_tickets + 1):

        category = random.choice(list(TICKET_ISSUES.keys()))

        ticket = {
            "Ticket_ID": f"TKT-{i:03d}",
            "Description": random.choice(TICKET_ISSUES[category]),
            "Category": category,
            "Urgency": random.choice(URGENCY_LEVELS),
            "Status": random.choice(STATUS_OPTIONS)
        }

        tickets.append(ticket)

    return tickets


def save_to_csv(tickets):
    """Save support tickets into a CSV file."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "Ticket_ID",
        "Description",
        "Category",
        "Urgency",
        "Status"
    ]

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(tickets)

    print(f"CSV file created successfully: {CSV_FILE}")


def main():
    """Execute the support ticket generation process."""

    random.seed(42)

    tickets = generate_tickets(50)

    save_to_csv(tickets)

    print(f"Total tickets generated: {len(tickets)}")
    print("Support ticket generation completed successfully!")


if __name__ == "__main__":
    main()
