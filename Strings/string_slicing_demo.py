# string_slicing_demo.py
# Practice string slicing in Python

text = "Hello, World!"

# Basic slicing
print(text[2:5])       # llo
print(text[:5])        # Hello
print(text[2:])        # llo, World!

# Negative indexing
print(text[-5:-2])     # orl

# Using step values
print(text[::2])       # Hlo ol!
print(text[1::2])      # el,Wrd

# Reverse the string
print(text[::-1])      # !dlroW ,olleH

# Slice with start, end, step
print(text[0:8:2])     # Hlo

# Practice with your own string
my_string = "Python slicing practice"
print(my_string[0:6])      # Python
print(my_string[7:14])     # slicing
print(my_string[-8:])      # practice
print(my_string[::3])      # Ptnic
