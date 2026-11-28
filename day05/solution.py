
import pandas as pd

contract = {
  "required": ["id", "category", "priority"],
  "category": ["billing", "technical"],
  "priority": ["low", "high"],
}

tickets = [
        {"id": "T1", "category": "billing", "priority": "high"},
        {"id": "T2", "category": "spam", "priority": "low"},
]

pd.DataFrame(tickets)


def is_valid(ticket, contract):
    """Return True if a ticket satisfies the data contract."""
    ticket_id = ticket.get("id")
    if ticket_id is None or ticket_id == "":
        return False

    for field in contract["required"]:
        value = ticket.get(field)
        if value is None or value == "":
            return False

    return (
        ticket.get("category") in contract["category"]
        and ticket.get("priority") in contract["priority"]
    )


def validate_tickets(tickets, contract):
    """Return sorted lists of valid and quarantined ticket IDs."""
    valid_ids = []
    quarantined_ids = []

    for ticket in tickets:
        ticket_id = ticket.get("id")

        if is_valid(ticket, contract):
            valid_ids.append(ticket_id)
        elif ticket_id is None or ticket_id == "":
            quarantined_ids.append("<no-id>")
        else:
            quarantined_ids.append(ticket_id)

    return sorted(valid_ids), sorted(quarantined_ids)


if __name__ == "__main__":
    print(validate_tickets(tickets, contract))
    
