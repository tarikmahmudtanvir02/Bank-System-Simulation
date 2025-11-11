name = "Tanvir"  # This is a string.
quote = """ Thsi is a multiline string 
"""
print(name, quote)

 # Each character in a string has an index starting from 0
print(name[0]) 
print(name[1])
print(name[2])
print(name[3])

# negative indexing - count for end.
print(name[-2])
print(name[-1])

# Slicing String
print(name[0:3])

# It will start from 0 index and ends at index 3
print(name[:3])

# It will start from index 2 and ends at n-1 index.
print(name[2:])

# take every 2nd character from the string 
# string[ start:end:step ] [start 0 , ends n-1, step 2] -- (step - how many characters to skip each time)
print(name[::2])

# step = -1, which means go backwards (reverse order).
# Use for print a string in reverse 
NAME = input("Enter your name : ")
print(NAME[::-1])

#Concatenation - {Concatenation simply means joining two or more strings together.}
FirstName = input("Enter your first name :")
LastName = input("Enter Your last name : ")
print(FirstName+ LastName)
print(FirstName + " " + LastName)

# Repetition(*)
r = 'ha'
print(r*5)
