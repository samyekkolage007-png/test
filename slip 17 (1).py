#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Write a Python program to accept a string and replace all occurrences of a spaces with a colon and comma with dot.
#Display modified string.

# Accept input
s = input("Enter a string: ")

# Replace space with ':' and comma with '.'
s = s.replace(" ", ":")
s = s.replace(",", ".")

# Display result
print("Modified string:", s)


# In[2]:


#Write a python program to create a list, string and tuple in python. 
#Apply random module to display unique multiple random elements from above created sequence type.

import random

# Create list, string, tuple
my_list = [1, 2, 3, 4, 5]
my_string = "PYTHON"
my_tuple = (10, 20, 30, 40, 50)

# Random unique elements
print("List:", random.sample(my_list, 3))
print("String:", random.sample(my_string, 3))
print("Tuple:", random.sample(my_tuple, 3))


# In[4]:


#Write a python program using user define function to accept a number and perform the following task:
#a) Check number is Armstrong or not.
#b) Calculate and display sum of digits till single digit [e.g. - 558 = 18 = 9]

# Function to check Armstrong number
def is_armstrong(n):
    s = str(n)
    power = len(s)
    total = 0
    
    for digit in s:
        total += int(digit) ** power
    
    if total == n:
        return True
    else:
        return False


# Function to find sum of digits till single digit
def digit_sum(n):
    while n >= 10:
        s = 0
        for d in str(n):
            s += int(d)
        n = s
    return n


# Accept input
num = int(input("Enter a number: "))

# Check Armstrong
if is_armstrong(num):
    print("Armstrong Number")
else:
    print("Not Armstrong Number")

# Sum of digits till single digit
print("Single digit sum:", digit_sum(num))


# In[ ]:




