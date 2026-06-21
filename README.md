# Tip Calculator

A simple Python utility to calculate tips and split bills.

## Usage

```python
from tip_calculator import calculate_tip, split_bill

tip = calculate_tip(85.00, 18)   # 15.3
total = 85.00 + tip
per_person = split_bill(total, 4)  # 25.08
```

Or run directly:

```bash
python tip_calculator.py
```

## Functions

- `calculate_tip(bill_amount, tip_percent)` — returns the tip amount
- `split_bill(total, num_people)` — returns the amount each person owes
