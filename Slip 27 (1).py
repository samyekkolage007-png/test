#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Write a Python program that generates a random radius and computes the circumference of a circle using the math module.
#(Use 3.14 as the value of π)
import random
import math

# Generate random radius
r = random.randint(1, 10)

# Calculate circumference (using π = 3.14)
circumference = 2 * 3.14 * r

# Display result
print("Radius:", r)
print("Circumference of circle:", circumference)


# In[2]:


#Write a python program to check the validity of a password given by the user. 
#The password should satisfy the following criteria:
#a) Contain at least 1 letter between a and z
#b) Contain at least 1 number between 0 and 9
#c) Contain at least 1 character from $, #, @
#d) Minimum length of password: 6
#e) Maximum length of password: 12

import re

# Accept password
pwd = input("Enter password: ")

# Pattern
pattern = r'^(?=.*[a-z])(?=.*[0-9])(?=.*[$#@]).{6,12}$'

# Check validity
if re.match(pattern, pwd):
    print("Valid Password")
else:
    print("Invalid Password")


# In[3]:


import os

# List all files
files = os.listdir()

print("Files in current directory:")
for f in files:
    print(f)

# Count .py files
py_files = [f for f in files if f.endswith(".py")]
print("\nTotal .py files:", len(py_files))

# Display content of one .py file
if py_files:
    print("\nContent of", py_files[0], ":\n")
    
    f = open(py_files[0], "r")
    print(f.read())
    f.close()
else:
    print("\nNo .py file found")


# In[ ]:




