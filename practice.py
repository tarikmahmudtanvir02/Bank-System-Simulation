# Password = "" 

# while Password != "118362Tanvir":
#     Password = input("Enter you password: ")
    
#     if Password == "118362Tanvir":
#         print("Access Granted.")

#     else:
#         print("Wrong password,Try again.")


        # Improved Version 
attempts = 5
SavedPassword = 'Tanvir007'

while attempts > 0:
    password = input("Enter your password: ")  # keep as string input

    if password == SavedPassword:
        print("Access Granted.")  # fixed spelling
        break
    else:
        attempts -= 1
        print(f"Wrong password! {attempts} attempts left.")    

if attempts == 0:
    print("Too many attempts. Try again after 26 minutes.")


