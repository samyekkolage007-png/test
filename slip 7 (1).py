#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Write a python program to accept a string, extract all words that start with a capital letter and remove all special characters from a string. Display modified string.
#(Accept input from user)

# Accept input
text = input("Enter a string: ")

# Extract words starting with capital letter
words = text.split()
cap_words = []

for w in words:
    if w[0].isupper():
        cap_words.append(w)

# Remove special characters
clean_text = ""
for ch in text:
    if ch.isalnum() or ch == " ":
        clean_text += ch

# Display results
print("Capital words:", cap_words)
print("Modified string:", clean_text)


# In[2]:


# Accept file name
fname = input("Enter file name: ")

try:
    # Open source file
    f1 = open(fname, "r")
    
    # Create destination file
    f2 = open("newfile.txt", "w")
    
    # Read content
    data = f1.read()
    
    # Copy content
    f2.write(data)
    
    # Close files
    f1.close()
    f2.close()
    
    # Display new file content
    f2 = open("newfile.txt", "r")
    content = f2.read()
    print("\nNew File Content:\n", content)
    
    # Count lines, words, characters
    lines = content.split("\n")
    words = content.split()
    chars = len(content)
    
    print("\nTotal Lines:", len(lines))
    print("Total Words:", len(words))
    print("Total Characters:", chars)
    
    f2.close()

except FileNotFoundError:
    print("File does not exist!")


# In[ ]:




