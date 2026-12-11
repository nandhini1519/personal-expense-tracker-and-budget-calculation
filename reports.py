from transactions import transactions


# View Financial Summary
def view_financial_summary():
    user_id = input("Enter User ID: ")
 
    total_income = 0
    total_expense = 0
 
    for t in transactions:
 
        if t["user_id"] == user_id:
 
            if t["type"] == "Income":
                total_income += t["amount"]
 
            elif t["type"] == "Expense":
                total_expense += t["amount"]
 
    balance = total_income - total_expense
 
    print("\n----- FINANCIAL SUMMARY -----")
    print("Total Income:", total_income)
    print("Total Expense:", total_expense)
    print("Available Balance:", balance)
    with open("financial_summary.txt", "a") as file:
        file.write("\n----- FINANCIAL SUMMARY -----\n")
        file.write(f"User ID: {user_id}\n")
        file.write(f"Total Income: {total_income}\n")
        file.write(f"Total Expense: {total_expense}\n")
        file.write(f"Available Balance: {balance}\n")
        file.write("--------------------------------\n")

    print("\nFinancial Summary Saved Successfully!")


# Generate Monthly Report
def generate_monthly_report():

    user_id = input("Enter User ID: ")
    month = input("Enter Month (YYYY-MM): ")

    total_income = 0
    total_expense = 0

    for t in transactions:

        if t["user_id"] == user_id and t["date"] == month:

            if t["type"] == "Income":
                total_income += t["amount"]

            elif t["type"] == "Expense":
                total_expense += t["amount"]

    print("\n----- MONTHLY REPORT -----")
    print("Month:", month)
    print("Total Income:", total_income)
    print("Total Expense:", total_expense)
    print("Balance:", total_income - total_expense)
