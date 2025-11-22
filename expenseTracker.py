import pymongo
from datetime import datetime
from bson import ObjectId

class ExpenseTracker:
    # Mongodb Connection
    def __init__(self):
        try:
            connection = pymongo.MongoClient("localhost", 27017)
            self.database = connection["Expense_Tracker"]
            self.collection = self.database["expenses_details"]
        except Exception as error:
            print(error)
    # Amonut Validation
    def valid_amount(self,amount):
        if amount == 0:
            print("\nInvalid amount.\n\n")
            return False
        elif amount < 0:
            print("Invalid amount. Please enter a positive number.")
            return False
        else:
            return True

    # Date Validation
    def validate_date(self, date_str):
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return True
        except ValueError:
            print("Invalid date format. Please enter a date in the format YYYY-MM-DD.")
            return False

    # Add expense to Database
    def add_expense(self, expense):
        try:
            self.collection.insert_one(expense)
            return True
        except Exception as error:
            print(error)
            return False

    # Option Menue
    def menu(self):
        print("\n\nPersonal Expenses Tracker\n************************\n1. Add New Expense\n2. View All Expenses\n3. View Total Expenses\n4. Delete an Expense\n5. Exit")
        try:
            option: int = int(input('Choose an option: '))
            if option == 1:
                self.add_new_expense()
            elif option == 2:
                self.view_all_expenses()
            elif option == 3:
                self.view_total_expenses()
            elif option == 4:
                expense_id :str = input("Enter the ID of the expense to delete: ")
                self.delete_expense(expense_id)
            elif option == 5:
                print("Exiting.....")
                exit()
            else:
                print("\nInvalid Option\n\n")
        except Exception as error:
            print('\n',error,"\n\n")

    def add_new_expense(self):
        description : str = input("Enter expense description: ")
        amount : float = float(input("Enter expense amount: "))
        if not self.valid_amount(amount):
            return
        date_str: str = input("Enter date (YYYY-MM-DD): ")
        if not self.validate_date(date_str):
            return
        expense = Expense(description, amount, date_str)
        self.add_expense(expense.to_dict())
        print("Expense added successfully!")

    def view_all_expenses(self):
        try:
            for expense in self.collection.find():
                print(f"ID: {expense['_id']}, Description: {expense['description']}, Amount: {expense['amount']}, Date: {expense['date']}")
        except Exception as error:
            print(error)

    def view_total_expenses(self):
        try:
            total_expenses = 0
            for expense in self.collection.find():
                total_expenses += expense['amount']
            print(f"Total Expenses: {total_expenses}")
        except Exception as error:
            print(error)

    def delete_expense(self, expense_id):
        try:
            self.collection.delete_one({"_id": ObjectId(expense_id)})
            print("\nExpense Deleted Successfully!")
        except Exception as error:
            print(error)
class Expense:
    def __init__(self, description, amount, date):
        self.description = description
        self.amount = amount
        self.date = date

    def to_dict(self):
        return {
            "description": self.description,
            "amount": self.amount,
            "date": self.date,
        }

if __name__ == "__main__":
    expense_tracker: ExpenseTracker = ExpenseTracker()
    while True:
        expense_tracker.menu()