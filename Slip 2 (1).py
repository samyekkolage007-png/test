#!/usr/bin/env python
# coding: utf-8

# In[2]:


## Write a python program to accept a string, Count total number of vowels, consonants and 
#special symbols from it.

text = input("Enter a string: ")

vowels = "aeiouAEIOU"
v_count = 0
c_count = 0
s_count = 0

for ch in text:
    if ch.isalpha(): 
        if ch in vowels:
            v_count += 1
        else:
            c_count += 1
    else:
        s_count += 1

print("Total Vowels:", v_count)
print("Total Consonants:", c_count)
print("Total Special Symbols:", s_count)



# In[3]:


import pandas as pd
import numpy as np

data = {
    "Player": ["Hardik Pandya", "K L Rahul", "Andre Russel",
               "Jasprit Bumrah", "Virat Kohli", "Rohit Sharma"],
    "Team": ["Mumbai Indians", "Kings Eleven", "Kolkata Knight Riders",
             "Mumbai Indians", "RCB", "Mumbai Indians"],
    "Category": ["Batsman", "Batsman", "Batsman",
                 "Bowler", "Batsman", "Batsman"],
    "BidPrice": [13, 12, np.nan, 10, 17, np.nan],
    "Runs": [1000, 2400, 900, 200, 3600, 3700]
}

df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

# a) First 2 rows
print("\nFirst 2 rows:\n", df.head(2))

# b) Last 3 rows
print("\nLast 3 rows:\n", df.tail(3))

# c) Check null values
print("\nNull values in DataFrame:\n", df.isnull())

# d) Replace null with mean
df["BidPrice"].fillna(df["BidPrice"].mean(), inplace=True)
print("\nDataFrame after replacing null values:\n", df)

# e) Most expensive player
max_price = df["BidPrice"].max()
expensive_player = df[df["BidPrice"] == max_price]["Player"]
print("\nMost expensive player:\n", expensive_player.values)

# f) Total players per team
team_count = df["Team"].value_counts()
print("\nTotal players per team:\n", team_count)


# In[4]:


## Write a Python program to demonstrate a user-defined exception that checks whether the entered 
#marks are between 0 and 100. Display an appropriate message for invalid input and out-of-range 
#values. Also display Grade of marks.

class InvalidMarksError(Exception):
    pass

try:
    marks = int(input("Enter marks (0-100): "))

    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks should be between 0 and 100.")

    # Display grade
    if marks >= 90:
        grade = "A+"
    elif marks >= 75:
        grade = "A"
    elif marks >= 60:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    elif marks >= 40:
        grade = "D"
    else:
        grade = "Fail"

    print("Valid Marks Entered:", marks)
    print("Grade:", grade)

except InvalidMarksError as e:
    print("Error:", e)

except ValueError:
    print("Error: Please enter valid numeric marks.")


# In[ ]:




