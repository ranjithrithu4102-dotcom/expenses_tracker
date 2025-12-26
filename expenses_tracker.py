import json 
import os 
from datetime import datetime

filename="expenses.json"


# -------- File Handling -------- #
def load_expenses():
    if not os.path.exists(filename):
        return[]
    
    with open(filename,"r")as file:
        return json.load(file)
    

def save_expenses(expenses):
    with open(filename,"w")as file:
        json.dump(expenses,file,indent=4)   


# -------- Add Expenses -------- #
def add_expenses():
    try:
        amount=float(input("enter amount: "))
        category=input("enter category: ").capitalize()
        date=datetime.now().strftime("%Y-%m-%d")
        expense={"amount":amount,"category":category,"date":date}
        
        expenses=load_expenses()
        expenses.append(expense)
        save_expenses(expenses)

        print("expense added successfully!")

    except ValueError:
        print("invaild amount!")    

# -------- View Expenses -------- #    
def view_expenses(): 
    expenses=load_expenses()   

    if not expenses:
        print("no expenses found")
        return
    
    for i ,exp in enumerate(expenses,start=1):
        print(f"{i}. {exp['date']} | ₹{exp['amount']} | {exp['category']}")

# -------- Monthly Expenses -------- # 
def monthly_expenses():
    month=input("enter month (yyyy-mm): ") 

    expenses=load_expenses()
    

    total=0

    for exp in expenses:
        if exp['date'].startswith(month):
            total+=exp["amount"]

    print(f"{month}:${total}")        


# -------- Menu -------- # 
while True:
        print("==== Personal Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Summary")
        print("4. Exit")
       
        choice=input("enter an option: ")

        if choice == "1":
            add_expenses()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_expenses()
        elif choice=="4":
            print("thank you !")
            break
        else:
            print("invaild choice!")