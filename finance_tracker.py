# Personal Finance Tracker Program
# CIS-30A Course Project - Option 2

import datetime

class FinancialRecord:
    def __init__(self, income, expenses_list, savings_goal):
        self.income = income
        self.expenses_list = expenses_list
        self.savings_goal = savings_goal

    def calculate_total_expenses(self):
        total = 0
        for expense in self.expenses_list:
            total += expense
        return total

    def calculate_remaining_balance(self):
        total_expenses = self.calculate_total_expenses()
        remaining = self.income - total_expenses - self.savings_goal
        return remaining


class MonthlyRecord(FinancialRecord):
    def update_income(self, new_income):
        self.income = new_income

    def add_expense(self, amount):
        self.expenses_list.append(amount)

    def update_savings_goal(self, new_goal):
        self.savings_goal = new_goal


def display_menu():
    print("\n--- PERSONAL FINANCE TRACKER MENU ---")
    print("1. Enter income")
    print("2. Add expense")
    print("3. Update savings goal")
    print("4. View summary")
    print("5. Save summary to file")
    print("6. Exit")


def get_float_input(prompt_text):
    while True:
        try:
            value = float(input(prompt_text))
            return value
        except ValueError:
            print("Invalid number. Please try again.")


def generate_summary(record):
    total_expenses = record.calculate_total_expenses()
    remaining = record.calculate_remaining_balance()

    summary = (
        "\n--- FINANCIAL SUMMARY ---\n"
        f"Income: ${record.income:.2f}\n"
        f"Total Expenses: ${total_expenses:.2f}\n"
        f"Savings Goal: ${record.savings_goal:.2f}\n"
        f"Remaining Balance: ${remaining:.2f}\n"
        f"Generated on: {datetime.datetime.now()}\n"
    )
    return summary


def save_summary_to_file(summary_text):
    with open("finance_summary.txt", "w") as file:
        file.write(summary_text)
    print("Summary saved to finance_summary.txt")


def main():
    expenses_list = []
    income = 0
    savings_goal = 0

    record = MonthlyRecord(income, expenses_list, savings_goal)

    while True:
        display_menu()
        choice = input("Choose an option (1-6): ")

        if choice == "1":
            new_income = get_float_input("Enter income amount: $")
            record.update_income(new_income)

        elif choice == "2":
            expense = get_float_input("Enter expense amount: $")
            record.add_expense(expense)

        elif choice == "3":
            new_goal = get_float_input("Enter new savings goal: $")
            record.update_savings_goal(new_goal)

        elif choice == "4":
            summary = generate_summary(record)
            print(summary)

        elif choice == "5":
            summary = generate_summary(record)
            save_summary_to_file(summary)

        elif choice == "6":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1–6.")


if __name__ == "__main__":
    main()
