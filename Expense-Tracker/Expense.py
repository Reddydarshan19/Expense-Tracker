


print("                Expense Tracker By Darshan 😎")
print("")

while True:
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expenses")
    print("4. Delete Expenses")
    print("5. Exit App")
    print("")

    try:
        a = int(input("Enter Your Choice : "))
        print("")

        if a == 1:
            item = input("Enter Item Name : ")
            if item == "":
                print("You left the item name empty first fill it 😐")
                print("")
                continue
            try: 
                amount = int(input("Enter Item Amount : "))
                
                print("")
                file = open("Expense.txt","a")
                file.write(f"{item} - {amount} $\n")
                file.close()
                print("Added Successfully ✅")
                print("")

            except ValueError:
                print("Enter Amount 🚫")
                print(" ")

        elif a == 2:
            try:
                file = open("Expense.txt","r")
                data = file.readlines()
                file.close()
                if not data:
                    print("No Expense Found Go And Add Some Expense 🙄")
                    print(" ")
                else:
                    print('⬇️   Your Expenses List : ')
                    print("")

                    for i in range(len(data)):
                        print(f'{i + 1}. {data[i].strip()}')
                        print('')

            except FileNotFoundError:
                print("First Add Expense 😊")
                print("")

        elif a == 3:
            try:
                file = open("Expense.txt","r")
                lines = file.readlines()
                file.close()
                if not lines:
                    print("First Add Expense !")
                    print("")
                else:
                    total = 0
                    for line in lines:
                        parts = line.split("-")
                        amount = int(parts[1].strip().replace(" $", "").replace("$", ""))
                        total = total + amount 
                    print(f'Your Total Expense : {total} $')
                    print("")
            except FileNotFoundError:
                print("First Add Expense 😊")
                print("")

        elif a == 4:
            try:
                file = open("Expense.txt", "r")
                tasks = file.readlines()
                file.close()
                if not tasks:
                    print("No Expense To Delete !")
                    print('')
                else:
                    print("⬇️   Your All List:")
                    print("")

                    for i in range(len(tasks)):
                        print(f'{i + 1}. {tasks[i].strip()}')
                        
                    try:
                        print("")
                        nums = input("Enter list number to delete : ")
                        if nums == "":
                            print("You left it empty while deleting the task 🧐")
                            print("")
                        else:
                            nums = nums.split()
                            for n in sorted(nums, reverse = True):
                                n = int(n)
                                if 1<= n <= len(tasks):
                                    tasks.pop(n - 1)
                                    file = open("Expense.txt", "w")
                                    file.writelines(tasks)
                                    file.close()
                                    print("")
                                    print("Expense deleted successfully ✅")
                                    print("")
                                else:
                                    print("You Entered The Wrong Expense Number To Delete....")
                                    print("")
                    except ValueError:
                        print("Choose From The List Only. (To Delete It ✖️)")
                        print("")
                            
            except FileNotFoundError:
                print("First Add Expense 😊")
                print("")

        elif a == 5:
            print("App Closed Thankyou 😁")
            print("")
            break

        else:
            print("Choose From The Menu Only BRO🚫. (1 to 5)")
            print("")

    except ValueError:
        print("Choose From The Menu Only 🚫. (1 to 5)")
        print(" ")