#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Q1. Write a python program to accept a string, find all words that do not contain vowels.

def words_without_vowels(input_string):
    vowels = "aeiouAEIOU"
    words = input_string.split()
    
    result = []
    
    for word in words:
        has_vowel = False
        for char in word:
            if char in vowels:
                has_vowel = True
                break
        
        if not has_vowel:
            result.append(word)
    
    return result


# Accept input from user
text = input("Enter a string: ")

# Call function
no_vowel_words = words_without_vowels(text)

# Display result
print("Words without vowels:", no_vowel_words)


# In[2]:


# Accept input
m = int(input("Enter value of m: "))
n = int(input("Enter value of n: "))

# Check condition
if m >= n:
    print("Error: m should be less than n")
else:
    # Function to check prime
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                return False
        return True

    # List comprehension to generate primes
    primes = [x for x in range(m, n+1) if is_prime(x)]

    print("Prime numbers between", m, "and", n, "are:")
    print(primes)


# In[ ]:




