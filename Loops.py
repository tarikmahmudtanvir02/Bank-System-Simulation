# Loops are used to repeat a block of code multiple times.
# In Python, the two main types of loops are: for and while.


                    # FOR LOOP - If you know how many time it will repet

# Example 1: Using a for loop with range(start ,stop)
for i in range(1, 3):  # range(1, 3) generates numbers 1 and 2 (the end value 3 is excluded)
    print("R")

# Example 2: Iterating over a list
Grocery = ['milk', 'egg', 'mustard oil', 'onion',
           'butter', 'fruits', 'washing powder']

# You can set count to any number (e.g., 5 → numbering will start from 5)
count = 1

for item in Grocery:   # 'item' is a variable that takes each element from the list one by one
    print(count, item)
    count += 1


        # WHILE LOOP - If you don't  know how many time it will  repet (Continue until condition is False)







