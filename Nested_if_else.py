Age = int(input("Enter your Age: "))
Salary = int(input("Enter your salary: "))
Gender = input("Enter your gender: ")

if Age >= 18:
    if Salary >= 50000:
        if Gender == "Male":
            print("You can Get the car ")
        else:
            print("Sorry ! we do't sell our car to a women ")
    else:
        print("sorry Your monthly salary is not enough ")

else:
    print("We don't sell car to boys .")
    
