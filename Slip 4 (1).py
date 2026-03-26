#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Write a Python program to create a list of elements. 
#Shuffle the elements of a given list and display the list. [Hint: Use random.shuffle()]
import random

elements = [10, 20, 30, 40, 50]

print("Original List:")
print(elements)

random.shuffle(elements)

print("\nShuffled List:")
print(elements)


# In[2]:


import pandas as pd

data = pd.DataFrame({
    "Item": ["Pencil", "Pencil", "Pen", "Pen", "Eraser"],
    "Company": ["Apsara", "Natraj", "Cello", "Parkar", "Apsara"],
    "Count": [15, 20, 25, 35, 20],
    "Price": [250, 200, 600, 900, 300]
})

print("Original DataFrame:\n", data)

# a) Rows with label "Pencil"
print("\n(a) Rows with 'Pencil':\n", data[data["Item"] == "Pencil"])

# b) Change Eraser count to 25
data.loc[data["Item"] == "Eraser", "Count"] = 25
print("\n(b) After updating Eraser count:\n", data)

# c) Only Company and Price columns
print("\n(c) Company and Price columns:\n", data[["Company", "Price"]])

# d) Rows with labels 'Pencil' and 'Pen'
print("\n(d) Rows with 'Pencil' and 'Pen':\n", data[data["Item"].isin(["Pencil", "Pen"])])

# e) Rename column Count to Quantity
data.rename(columns={"Count": "Quantity"}, inplace=True)
print("\n(e) After renaming column:\n", data)


# In[3]:


#Write a python program for following
#a) Create a file which stores the first name, middle name and last name of your 5 friends
#b) Display contents of file
#c) Append other 5 friend’s names
#d) Display modified file contents

# a) Create a file and write 5 friends' names
with open("friends.txt", "w") as f:
    for i in range(5):
        first = input("Enter first name: ")
        middle = input("Enter middle name: ")
        last = input("Enter last name: ")
        f.write(f"{first} {middle} {last}\n")

# b) Display contents of file
print("\nContents of file:")
with open("friends.txt", "r") as f:
    print(f.read())

# c) Append 5 more friends' names
with open("friends.txt", "a") as f:
    for i in range(5):
        first = input("Enter first name (append): ")
        middle = input("Enter middle name (append): ")
        last = input("Enter last name (append): ")
        f.write(f"{first} {middle} {last}\n")

# d) Display modified file contents
print("\nModified file contents:")
with open("friends.txt", "r") as f:
    print(f.read())


# In[ ]:




