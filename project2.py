#Expense Traker project


expenses=[]
print("Welcome to Expense Tracker!!: Kharcha Kam Kaiya Karo")

while True:
    print("===MENU===")
    print("1.Add Expense")
    print("2. View All Expenses")
    print("3. View Total Amount")
    print("4.Exit")

    choice=input("please Enter Your Choice:")

    if choice =="1":
        date=input("Enter the date?:")
        categorey=input("Enter the categorey? (Food,Travel,Makeup,Books):")
        description=input("Enter Short Description:")
        amount=float(input("Enter the Amount:"))

        expense= {
            "date": date,
            "categorey": categorey,
            "description": description,
            "amount": amount
        }
        expenses.append(expense)
        print("\n Expense Added Successfully")


   
    elif choice =="2":
        if(len(expenses)== 0):
            print("No Expense Added go and spend money")
        else:
            print("====== This is your Expenses=======")
            count=1
            for eachspending in expenses:
                print(f"{count}-> {eachspending["date"]} | {eachspending["categorey"]} | {eachspending["description"]} | {eachspending["amount"]}")
                count=count+1

    
    
    elif choice =="3":
        total=0
        for eachspending in expenses:
            total=total + eachspending["amount"]
        
        print("\n TotalAmount=",total)

    
    
    elif choice =="4":
        print("THANKYOU!!! for using my our system")
        break
    else:
        print("INVALID CHOICE TRY AGAIN")









    

