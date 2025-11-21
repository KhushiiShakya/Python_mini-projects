#EXPENSES TRACKER

expenses = [] #list of expenses in dictionary format
print("...Welcome to Expense Tracker...")

while True:
    print("=====Here's your MENU=====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice = int(input("Please Enter your Choice (1-4) : "))

    #1. Add Expense
    if(choice == 1):
        date = input("Enter the date of expense (dd/mm/yyyy) : ")
        category = input("Enter the category of expense (e.g.: Food, Travel, Rent, Books, etc.) : ")
        description = input("Enter the details of expenses : ")
        amount = float(input("Enter the amount spent : "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)
        print("\n Expense is added successfully...!")

    #2. View all expenses
    elif(choice == 2):
        if(len(expenses)==0):
            print("No expenses added!!")
        else:
            print("=====This is all your expenses=====")
            count=1
            for eachexpense in expenses:
                print(f"Expense number {count} -> {eachexpense["date"]}, {eachexpense["category"]}, {eachexpense["description"]}, {eachexpense["amount"]}")
                count+=1
    
    #3. View Total Expenses
    elif(choice == 3):
        total=0
        for eachexpnse in expenses:
            total+=eachexpnse["amount"]
        
        print("\n Total Expense : ", total)

    #4. Exit
    elif(choice == 4):
        print("\n Thankyou for choosing our software for your convinience!")
        break
    
    else:
        print("INVALID CHOICE!!. PLEASE TRY AGAIN...")