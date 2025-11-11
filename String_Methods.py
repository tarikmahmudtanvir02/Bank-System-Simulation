        # Case Changing Methods
NAME = "Tarik mahmud Tanvir "
print(NAME.upper())
print(NAME.lower())
print(NAME.title()) # Capitalize each word
print(NAME.strip()) # Remove spaces at ends
print(NAME.replace('Tanvir','Ranvir')) # Replace text

item = " banana mango apple orange "
print(item.split())     # Split into list 


List = ["physic", "chemistry","Biology","Bangla","English"]
# print(List.join())"?"

            # Searching & Finding
# The first "o" appears at index 15            
quote = "Hustle untill your money makes money"     
print(quote.find("o"))   # find the fist o appare on quote 
print(quote.count("o"))  # count how many o is on quote
print(quote.rfind("o"))  # the last o appare on the index 32


            ## Checking Methods (Return True / False) 

Bio = "Hi , I am Tarik Mahmud Tanvir. I am 24 years old." 
print(Bio.startswith("Hi"))           
print(Bio.endswith("Hi"))           
print(Bio.isdigit())       # Checking all are digits or not , if yes - true , if no - false
print(Bio.isalnum())    # if all characters are letters or numbers and the string is not empty - true
                        # if the string contains spaces, symbols, or is empty - false
BIO = "Hi i am tarik mahmud tanvir"
print(BIO.isalpha())
print(len(BIO))  # Find out the lenght of a string 


        #  --- Escape Characters ---  #

print("I am \n tanvir")
print("I am \" tanvir")
print("I am \' tanvir")
print("I am \t tanvir")
print("I am \\ tanvir")


