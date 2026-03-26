#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Create a DataFrame from a dictionary {Subject_Name : Marks} and display the first 5 rows and last 5 rows of DataFrame
import pandas as pd

# Create dictionary
data = {
    "Math": 85,
    "Science": 90,
    "English": 78,
    "History": 88,
    "Geography": 82,
    "Physics": 91,
    "Chemistry": 87
}

# Create DataFrame
df = pd.DataFrame(list(data.items()), columns=["Subject_Name", "Marks"])

# Display first 5 rows
print("First 5 rows:\n", df.head())

# Display last 5 rows
print("\nLast 5 rows:\n", df.tail())


# In[2]:


#Write a Python program that accepts a filename from the user, opens the file in read mode and display the contents of files.
#The program should compute and display the total number of characters (including spaces), words, and lines present in the
#file. If file does not exist give appropriate message.

# Accept file name
fname = input("Enter file name: ")

try:
    # Open file in read mode
    f = open(fname, "r")
    
    content = f.read()
    
    # Display content
    print("\nFile Content:\n")
    print(content)
    
    # Count characters, words, lines
    char_count = len(content)
    word_count = len(content.split())
    line_count = len(content.split("\n"))
    
    # Display counts
    print("\nTotal Characters:", char_count)
    print("Total Words:", word_count)
    print("Total Lines:", line_count)
    
    f.close()

except FileNotFoundError:
    print("File does not exist!")


# In[ ]:




