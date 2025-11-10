# Use to make decisions. { if ,if..else, if..elif..else }

# if statement
Salary = int (input("Enter your salary to check your are able to have the cradit card : "))
if Salary <= 30000:
    print("Sorry you can't get the card")

# if ... else  statement
Age = int(input("Enter Your Age: "))

if Age >= 18:
    print("You can Vote.")

else:
    print("Soryy! you can't vote.")

    # if .. elif.. else statement
Marks = int(input("Enter your marks: "))
if Marks < 100 and Marks > 80:
    print("Congratulation You Got A+")
elif Marks < 80 and Marks > 50:
    print("You got A")

elif Marks < 50 and Marks > 40:
    print("You Got B ")

elif Marks < 40 and Marks > 33:
    print("You Just passed the exam with C ")

else:
    print("Sorry ! You failed in you exam")






