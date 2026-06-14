# models/budget_calculator.py

def calculate_budget(total_budget, days):

    total_budget = float(total_budget)
    days = int(days)

    daily_budget = total_budget / days

    return round(daily_budget, 2)