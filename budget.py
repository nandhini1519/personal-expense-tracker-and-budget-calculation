from transactions import transactions

# Store monthly budgets
budgets = {}


# Set Monthly Budget
def set_monthly_budget():

    user_id = input("Enter User ID: ")
    amount = float(input("Enter Monthly Budget: "))

    if amount > 0:
        budgets[user_id] = amount
        print("Monthly Budget Set Successfully!")
    else:
        print("Enter a Valid Budget!")


# View Budget Status
def view_budget_status():

    user_id = input("Enter User ID: ")

    if user_id in budgets:

        total_expense = 0

        for t in transactions:
            if t["user_id"] == user_id and t["type"] == "Expense":
                total_expense += t["amount"]

        budget = budgets[user_id]
        remaining = budget - total_expense

        print("\n----- BUDGET STATUS -----")
        print("Monthly Budget:", budget)
        print("Total Expense:", total_expense)
        print("Remaining Budget:", remaining)

    else:
        print("Please Set Your Monthly Budget First!")

