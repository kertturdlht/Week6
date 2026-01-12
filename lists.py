# item1 = "apples"
# item2 = "bread"
# item3 = "milk"
# item4 = "eggs"

import random


shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "cheese", "eggs"]

print(shopping_list[1])

shopping_list[1] ="bananas"
#len()
print(f"We have {len(shopping_list)} items on the list.")

#append()
"""shopping_list.append(["flour", "sugar", "baking powder"]) """

#extend()

shopping_list.append(["flour", "sugar", "baking powder"])

#remove()
""" shopping_list.remove("cheese") """

""" for item in shopping_list.copy():
    if item == "cheese":
        shopping_list.remove(item) """

#count()
""" n = shopping_list.count("cheese")

print(F"There are {n} cheese items on the list.") """

#index()

""" bananas_index = shopping_list.index("bananas")
shopping_list[bananas_index] = "apples" """
shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "cheese", "eggs"]

#item in 
""" found = "milk" in shopping_list """

""" for item in shopping_list:
    if item == "milk":
        found == True
        break """
""" 
if found:
    print("Milk is already on the list.")
else: 
    print("There is not milk on the list.")
 """
#sort 

""" shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "cheese", "eggs"] """

# print(f"We have {len(shopping_list)} items on the list.")

""" print(shopping_list)

shopping_list.sort(reverse=True)

print(shopping_list)"""

#reverse()

""" shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "cheese", "eggs"]

print(shopping_list)

shopping_list.reverse()

print(shopping_list) """

#random 
shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "cheese", "eggs"]

random_item = random.choice(shopping_list)

print(random_item)

""" for item in shopping_list:
    print(item)
 """

