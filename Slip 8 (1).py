#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Write a python program to accepts value of radius from user and calculate the area of a circle using function. 
#(Use 3.14 as the value of π).
# Function to calculate area
def area_circle(r):
    return 3.14 * r * r

# Accept radius from user
radius = float(input("Enter radius: "))

# Call function
area = area_circle(radius)

# Display result
print("Area of circle:", area)


# In[2]:


#Write a python program to create a list, string and tuple in python. 
#Apply random module to display unique multiple random elements from above created sequence type.
import random

# Create list, string, tuple
my_list = [10, 20, 30, 40, 50]
my_string = "PYTHON"
my_tuple = (1, 2, 3, 4, 5)

# Display random unique elements
print("From List:", random.sample(my_list, 3))
print("From String:", random.sample(my_string, 3))
print("From Tuple:", random.sample(my_tuple, 3))


# In[ ]:




