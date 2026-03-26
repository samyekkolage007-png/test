#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Write a program to replace all occurrences of ‘a’ with * in a String. (Ex. Samidha then output is
#S*midh*).
# Accept input
s = input("Enter a string: ")

# Replace 'a' with '*'
s = s.replace('a', '*')

# Display result
print("Modified string:", s)


# In[2]:


#Write a Python program that calculates the pass or fail status of multiple students.
#a) Define a function check_pass_fail(marks) to return "Pass" if marks ≥ 40, otherwise "Fail".
#b) Accept number of students and their marks.
#c) Display each student’s result.
#d) Print the total count of students who passed and failed.

# Function to check pass/fail
def check_pass_fail(marks):
    if marks >= 40:
        return "Pass"
    else:
        return "Fail"

# Accept number of students
n = int(input("Enter number of students: "))

pass_count = 0
fail_count = 0

# Accept marks and display result
for i in range(n):
    marks = int(input(f"Enter marks of student {i+1}: "))
    
    result = check_pass_fail(marks)
    print(f"Student {i+1}: {result}")
    
    if result == "Pass":
        pass_count += 1
    else:
        fail_count += 1

# Display total count
print("\nTotal Passed:", pass_count)
print("Total Failed:", fail_count)


# In[ ]:




