#!/usr/bin/env python
# coding: utf-8

# In[1]:


import os

# Get list of files and folders
items = os.listdir()

# Display items
print("Files and Folders in current directory:")
for i in items:
    print(i)


# In[2]:


# Accept input
num = input("Enter mobile number: ")

# Check conditions
if (len(num) == 10 and num[0] in "6789" and num.isdigit()):
    print("Valid Mobile Number")

elif (len(num) == 11 and num[0] == "0" and num[1] in "6789" and num.isdigit()):
    print("Valid Mobile Number")

elif (len(num) == 12 and num.startswith("91") and num[2] in "6789" and num.isdigit()):
    print("Valid Mobile Number")

else:
    print("Invalid Mobile Number")


# In[ ]:




