#!/usr/bin/env python
# coding: utf-8

# In[ ]:


#Create a data.csv file containing employee name, designation, salary of an employee. Write a python program to create a DataFrame using data.csv and 
#display the contents of DataFrame with statistical information of dataframe.


# In[7]:


import pandas as pd

# Read CSV file
df = pd.read_csv("data.csv")

# Display DataFrame
print("DataFrame:\n")
print(df)

# Display statistical information
print("\nStatistical Information:\n")
print(df.describe())


# In[5]:


import os
os.getcwd()


# In[8]:


import random

# Create list, string, tuple
l = [1, 2, 3, 4, 5]
s = "HELLO"
t = (10, 20, 30, 40, 50)

# Display random unique elements
print("List:", random.sample(l, 2))
print("String:", random.sample(s, 2))
print("Tuple:", random.sample(t, 2))


# In[ ]:





# In[ ]:




