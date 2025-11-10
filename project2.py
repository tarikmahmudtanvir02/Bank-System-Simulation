Balance = 5000
attempts = 3
username = 'tanvir'
passWord = '1234'


while attempts > 0:
    UserName = input("Enter a valid username: ")
    Password = input("Enter a valid Password: ")

    if UserName == username and Password == passWord:
        print("\n Logged In Successfully.\n")

        while True:
            print("\n--- ATM MENU ---")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                print(f"Your Current Balance: {Balance}")

            elif choice == 2:
                Deposit = float(input("Enter Deposite Amount: "))
                Balance = Balance + Deposit
                print(f"{Deposit} tk Deposite. New Balance is : {Balance}")

            elif choice == 3:
                Withdraw = float(input("Enter Withdraw Amount: "))
                if Withdraw > Balance:
                    print("Insufficent Balance.")
                else:
                    Balance = Balance - Withdraw
                    print(f" Withdraw:{Withdraw}.New Balance is : {Balance} ") 
            elif choice == 4:
                print("Exiting... Thank you!")   
         
                break 

        break    

                

       
    else:
        attempts -= 1 
        print(f"Invalid username or password. Attempts left: {attempts}")

    
