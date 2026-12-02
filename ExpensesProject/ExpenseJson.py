from ExpensesProject.myNewApi import load, Currency

import json

class Expense:
    def __init__(self, title, amount, date):
        self.title = title
        self.amount = float(amount)
        self.date = date

    def to_dict(self):
        return {"title": self.title, "amount": self.amount, "date": self.date}

    @classmethod
    def from_dict(cls, data):
        return cls(data['title'], data['amount'], data['date'])
    
class ExpenseTracker:

    def __init__(self, filename="expenses.json"):
        self.filename = filename
        self.items = self.load_expense()

    def load_expense(self):

        try:
            with open(self.filename, "r") as file:              
                data = json.load(file)
                return [Expense.from_dict(item) for item in data]
            
        except FileNotFoundError:
            print("File not found! creating new one")
            return []
        
        except json.JSONDecodeError:
             print("saved file was empty or corrupted. Starting fresh.")
             return []


    def save_expense(self):
        with open(self.filename, "w") as file:
            data_to_save = [exp.to_dict() for exp in self.items]
            json.dump(data_to_save, file, indent=4)

    def add_expenses(self, new_expense):  
        self.items.append(new_expense)
        self.save_expense()
        print("Expense added and saved!")

    def view_expense(self):
        total = 0
       
        if not self.items:
            print("No Expense saved at the moment")

        for exp in self.items:
            print(f"{exp.title:5} - {exp.amount:5} - {exp.date:5}")
            total+= exp.amount

            print("-" * 35)
            print(f"The total amount for expenses is ${total:.2f}")

    def delete_expense(self, expense_to_delete):
        for exp in self.items:
            if exp.title.strip().lower() == expense_to_delete.strip().lower():
                self.items.remove(exp)
                self.save_expense()
                print(f"{expense_to_delete} deleted!")
                return
                     
        print("No expense with that title")
                
    def filter_expense(self, filter_expense):
            total=0
            found = False
            for exp in self.items:
                if exp.title.strip().lower() == filter_expense.strip().lower() or exp.date.strip().lower() == filter_expense.strip().lower():
                    print(f"{exp.title:5} - {exp.amount:5} - {exp.date:5}")
                    total+= exp.amount
                    found= True
                   
            if not found:   
                print("No expense with that title or date")
                return
                    
                
            print("-" * 35)
            print(f"The total amount for expenses is ${total:.2f}")

    def convert_amount(self, target_code, rates):
        total = 0
        total_exp = 0
        found = False
      
        for c in rates:

            if c.base.upper() == target_code.strip().upper():
                print(c.base, c.amount)
                found=True
                break

        if not found:
            print("The target code is not found")
            return

        for exp in self.items:
            total_exp+= exp.amount
        print(f"The total amount in Expenses is {total_exp:.2f}")

        total = total_exp * c.amount
        print(f"The total amount is {total:.2f} in {c.base}")                
                
def validate(message):
    while True:
        try:
            amount = float(input(message))
            if amount <= 0:
                print("Amount must be greater than zero")
                continue
            else:
                return amount
        
        except ValueError:
            print("Invalid input! Please enter a valid input using digit combination (0-9)")


my_expense=ExpenseTracker()
#api = Currency()
rates = load()

if __name__ == "__main__":

    while True:
        print("--------Expenses MENU------------")
        print()
        print("----Enter 1 to Add Expenses------")
        print("----Enter 2 to View all Expense--")
        print("----Enter 3 to Delete Expense----")
        print("----Enter 4 to filter Expense----")
        print("--Enter 5 to Calculate Expense---")
        print("----Enter 6 to Exit--------------")
        print("---------------------------------")

        choic = input("Enter your choice: ").strip()
        
        if choic == "1":
            title = input("Enter the expense title: ")
            amount = validate("Enter the amount: ")
            date = input("Enter the date of the expense such as (jan 15 2026): ")
            new_expense = Expense(title, amount, date)
            my_expense.add_expenses(new_expense)

        elif choic=="2":
            my_expense.view_expense()

        elif choic == "3":
            title = input("Enter the expense title to delete: ")
            my_expense.delete_expense(title)

        elif choic == "4":
             filter = input("You can use title or date to filter: ")
             my_expense.filter_expense(filter)

        elif choic == "5":
             currency_code = input("Enter the target currency code: ")
             my_expense.convert_amount(currency_code, rates)


        elif choic == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid Choice, try again.")
