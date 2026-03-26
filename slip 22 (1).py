#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Accept input
m = int(input("Enter value of m: "))
n = int(input("Enter value of n: "))

try:
    result = m / n
    print("Result:", result)
    
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")


# In[1]:


import pandas as pd

# Create Student 1 DataFrame
student1 = pd.DataFrame({
    "ID": ["S1", "S2", "S3", "S4", "S5"],
    "Name": ["Anita", "Sakshi", "Om", "Raj", "Kanika"],
    "Age": [18, 23, 20, 21, 20]
})

# Create Student 2 DataFrame
student2 = pd.DataFrame({
    "ID": ["S2", "S4", "S5", "S6", "S7"],
    "City": ["Pune", "Nashik", "Mumbai", "Delhi", "Nanded"],
    "Marks": [97, 78, 86, 66, 54]
})

# Display DataFrames
print("Student 1:\n", student1)
print("\nStudent 2:\n", student2)

# Merge DataFrames
student3 = pd.merge(student1, student2, on="ID", how="inner")

# Display merged DataFrame
print("\nMerged DataFrame:\n", student3)


# In[ ]:




