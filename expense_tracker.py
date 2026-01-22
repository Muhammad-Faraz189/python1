expenses = []
print("Welcome to expense tracker.")

while True:
    print("====MENU===")
    print("1. Add Expense.")
    print("2. View All Expenses.")
    print("3. View Total Expenses.")
    print("4. Exit")
    choice = int(input("Please enter your choice here: "))
    if (choice == 1):
        date = int(input("Enter the date: "))
        category = input("where you spend your money like (Books,Travel,Grocery,Shopping): ")
        description = input("Give me more information: ")
        amount = float(input("Enter the amount: "))
        expense ={
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }
        expenses.append(expense)
        print("\nDone bro.expense added successfully.")
    elif(choice == 2):
        if len(expenses)==0:
            print("No expenses added.")
        else:
            print("===This is your expenses===")
            count = 1
            for eachexpense in expenses:
                print(f"expense  number {count} -> {eachexpense["date"]},{eachexpense["category"]},{eachexpense["description"]},{eachexpense["amount"]}")
                count+=1
    elif (choice ==3):
        total = 0
        for eachexpense in expenses:
            total = total + eachexpense["amount"]
            print(f"Total expenses: {total}")
    elif (choice == 4):
        print("Thank you to use our system.")
        break
    else:
        print("Invalid Choice.")        



      

         
         