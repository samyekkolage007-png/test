#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Q1. Write a python program to remove all whitespaces from a given string. Display modified string.

s = input("Enter a string: ")
s = s.replace(" ", "")
print("Modified string:", s)


# In[8]:


import pandas as  pd  

# Create DataFrame
data = pd.DataFrame({"Company": ["Apsara", "Natraj", "Cello", "Parkar", "Apsara"],
    "Count": [15, 20, 25, 35, 20],
    "Price": [250, 200, 600, 900, 300]
},index=["Pencil", "Pencil", "Pen", "Pen", "Eraser"])

print("Original DataFrame:\n", data)

# a) Rows with label "Pencil"
print("\n(a) Rows with 'Pencil':\n") # Get all rows with label "Pencil"
print(data.loc["Pencil"])

# b) Change Eraser count to 25
data.loc[data["Company"] == "Eraser", "Count"] = 25
print("\n(b) After updating Eraser count:\n", data)

# c) Only Company and Price columns
print("\n(c) Company and Price:\n", data[["Company", "Price"]])

# d) Rows with 'Pencil' and 'Pen'
print("\n(d) Rows with Pencil and Pen:\n")
print(data.loc[["Pencil","Pen"]])

# e) Add new column Colour
data["Colour"] = ["Red", "Blue", "Black", "Green", "White"]
print("\n(e) After adding Colour column:\n", data)


# In[ ]:




