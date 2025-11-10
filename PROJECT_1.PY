

attempts = 3
userName = "tarik"
PassworD = '1234'

while attempts > 0:
    user_name = input("Enter your username: ")
    password = input("Enter you password: ")

    if user_name == userName and password == PassworD:
        print("Logged In.")

        user = int(input("Enter a number : "))
        Balance = 50000

        if user == 1:
            

            print(f"Your Account Balance is : {Balance}")
        if user == 2:
            Diposite = float(input("Enter Diposite amount : "))
            print(f"Your Diposite amount is : {Diposite}")
        if user == 3:
            Withdraw_Balance = float(input("Enter Withdraw amount : "))
            print(f"Your Withdraw amount is : {Withdraw_Balance}")

        if Withdraw_Balance > Balance:
            print("Insufficient Balance")

        if user == 4:
            print("Exit")

            break

    else:
        print("Invalid UserName or Password.Try Again.")
    attempts -= 1

if attempts == 0:
    print("Too many failed attempts , please try again 25 minutes later.")
