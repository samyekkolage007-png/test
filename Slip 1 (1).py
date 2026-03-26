#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd

mobile_data = {
    "Mobile Name": ["iPhone 14", "Samsung Galaxy S23", "OnePlus 11", "Redmi Note 12"],
    "Price": [70000, 65000, 60000, 20000]
}


df = pd.DataFrame(mobile_data)


print("Mobile DataFrame:\n")
print(df)


# In[2]:


##Q2. Write a python program to list all files in a current directory. 
#Display total count of .py files and content of any one .py files.

import os

current_dir = os.getcwd()

files = os.listdir(current_dir)

print("All files in current directory:\n")
for file in files:
    print(file)

py_files = [file for file in files if file.endswith('.py')]
print("\nTotal number of .py files:", len(py_files))

if py_files:
    print("\nDisplaying content of:", py_files[0])
    
    with open(py_files[0], 'r') as f:
        content = f.read()
        print("\n----- File Content -----\n")
        print(content)
else:
    print("\nNo .py files found.")


# In[ ]:





# In[ ]:




