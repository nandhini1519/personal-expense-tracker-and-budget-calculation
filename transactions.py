# Store all transaction records
transactions = []
transaction_id = 1

# Add Income
def add_income():
    global transaction_id

    user_id = input("Enter User ID: ")
    amount = float(input("Enter Income Amount: "))
    category = input("Enter Category: ")
    date = input("Enter Date (YYYY-MM): ")

    transactions.append({
        "id": transaction_id,
        "user_id": user_id,
        "type": "Income",
        "amount": amount,
        "category": category,
        "date": date
    })

    transaction_id += 1
    print("Income Added Successfully!")


# Add Expense
def add_expense():
    global transaction_id

    user_id = input("Enter User ID: ")
    amount = float(input("Enter Expense Amount: "))
    category = input("Enter Category: ")
    date = input("Enter Date (YYYY-MM): ")

    transactions.append({
        "id": transaction_id,
        "user_id": user_id,
        "type": "Expense",
        "amount": amount,
        "category": category,
        "date": date
    })

    transaction_id += 1
    print("Expense Added Successfully!")


# View All Income Records
def view_all_income_records():
    user_id = input("Enter User ID: ")

    for t in transactions:
        if t["user_id"] == user_id and t["type"] == "Income":
            print(t)


# View All Expense Records
def view_all_expense_records():
    user_id = input("Enter User ID: ")

    for t in transactions:
        if t["user_id"] == user_id and t["type"] == "Expense":
            print(t)


# View All Transactions
def view_all_transactions():
    user_id = input("Enter User ID: ").strip()

    for t in transactions:
        if t["user_id"] == user_id:
            print(t)


# Search Transaction
def search_transaction():
    transaction_id = int(input("Enter Transaction ID: ").strip())
   
    for t in transactions:
        if t["id"] == transaction_id:
            print(t)
           
  
        print("Transaction Not Found!")


# Update Transaction
def update_transaction():
    transaction_id = int(input("Enter Transaction ID: ").strip())
    
    for t in transactions:
        if t["id"] == transaction_id:
            t["amount"] = float(input("Enter New Amount: "))
            t["category"] = input("Enter New Category: ")
            t["date"] = input("Enter New Date (YYYY-MM): ")

            print("Transaction Updated Successfully!")
            
            return
    
        print("Transaction Not Found!")


# Delete Transaction
def delete_transaction():
    transaction_id = int(input("Enter Transaction ID: ").strip())
   
    for t in transactions:
        if t["id"] == transaction_id:
            transactions.remove(t)
            print("Transaction Deleted Successfully!")
           
            return
   
        print("Transaction Not Found!")
