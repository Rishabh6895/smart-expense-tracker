
print("========== SMART EXPENSE TRACKER ==========")

# User information
name = input("Enter your name: ")
budget = float(input("Enter monthly budget: "))

# Expense inputs
food = float(input("Enter food expenses: "))
transport = float(input("Enter transport expenses: "))
shopping = float(input("Enter shopping expenses: "))
miscellaneous = float(input("Enter miscellaneous expenses: "))

# Calculations
total_expenses = food + transport + shopping + miscellaneous

remaining_budget = budget - total_expenses

average_daily_spending = total_expenses / 30

budget_utilization = (total_expenses / budget) * 100

# Budget status

if budget_utilization >= 100:
    status = "Budget exceeded or exhausted"

elif budget_utilization >= 80:
    status = "Warning: High spending"

elif budget_utilization >= 50:
    status = "Moderate spending"

else:
    status = "Safe spending"


# Display report
<<<<<<< HEAD
print("\n========== EXPENSE REPORT ==========")
=======
print("\n========== FINANCIAL REPORT ==========")
>>>>>>> practice/developer-b

print(f"Name: {name}")
print(f"Monthly Budget: ₹{budget:.2f}")

print(f"Food: ₹{food:.2f}")
print(f"Transport: ₹{transport:.2f}")
print(f"Shopping: ₹{shopping:.2f}")
print(f"Miscellaneous: ₹{miscellaneous:.2f}")

print(f"\nTotal Expenses: ₹{total_expenses:.2f}")
print(f"Remaining Budget: ₹{remaining_budget:.2f}")
print(f"Average Daily Spending: ₹{average_daily_spending:.2f}")
print(f"Budget Utilization: {budget_utilization:.2f}%")
print(f"Budget Status: {status}")

print("====================================")
