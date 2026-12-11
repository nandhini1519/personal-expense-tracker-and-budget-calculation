from users import create_user_profile, view_user_profile
from transactions import (
    add_income,
    add_expense,
    view_all_income_records,
    view_all_expense_records,
    view_all_transactions,
    search_transaction,
    update_transaction,
    delete_transaction
)
from budget import set_monthly_budget, view_budget_status
from reports import view_financial_summary, generate_monthly_report


def main():

    while True:

        print("\n===== PERSONAL EXPENSE TRACKER AND BUDGET MANAGEMENT SYSTEM =====")

        print("1. Create User Profile")
        print("2. View User Profile")
        print("3. Add Income")
        print("4. Add Expense")
        print("5. View All Income Records")
        print("6. View All Expense Records")
        print("7. View All Transactions")
        print("8. Search Transaction")
        print("9. Update Transaction")
        print("10. Delete Transaction")
        print("11. Set Monthly Budget")
        print("12. View Budget Status")
        print("13. View Financial Summary")
        print("14. Generate Monthly Report")
        print("15. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            create_user_profile()

        elif choice == "2":
            view_user_profile()

        elif choice == "3":
            add_income()

        elif choice == "4":
            add_expense()

        elif choice == "5":
            view_all_income_records()

        elif choice == "6":
            view_all_expense_records()

        elif choice == "7":
            view_all_transactions()

        elif choice == "8":
            search_transaction()

        elif choice == "9":
            update_transaction()

        elif choice == "10":
            delete_transaction()

        elif choice == "11":
            set_monthly_budget()

        elif choice == "12":
            view_budget_status()

        elif choice == "13":
            view_financial_summary()

        elif choice == "14":
            generate_monthly_report()

        elif choice == "15":
            print("Thank you for using PETBMS!")
            break

        else:
            print("Invalid Choice! Please try again.")


if __name__ == "__main__":
    main()

