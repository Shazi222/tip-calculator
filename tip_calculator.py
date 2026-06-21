"""Simple tip calculator."""


def calculate_tip(bill_amount, tip_percent):
    """Return the tip amount for a given bill and tip percentage."""
    if bill_amount < 0:
        raise ValueError("Bill amount cannot be negetive")
    if tip_percent < 0:
        raise ValueError("Tip percentage cannot be negative")
    return round(bill_amount * tip_percent / 100, 2)


def split_bill(total, num_people):
    """Return the amount each person owes when splitting a bill."""
    if num_people <= 0:
        raise ValueError("Number of people must be at least 1")
    return round(total / num_people, 2)


if __name__ == "__main__":
    bill = 85.00
    tip = calculate_tip(bill, 18)
    total = bill + tip
    per_person = split_bill(total, 4)
    print(f"Bill: ${bill:.2f}")
    print(f"Tip (18%): ${tip:.2f}")
    print(f"Total: ${total:.2f}")
    print(f"Per person (4 people): ${per_person:.2f}")
