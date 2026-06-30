# variables_demo.py
# Demonstrate different types of variables in Python

# 1. Numeric Types
integer_var = 42
float_var = 3.14
complex_var = 3 + 3j

# 2. Sequence Types
string_var = "Hello Python!"
list_var = [1, 3, 5]
tuple_var = (24, 45, 2)
range_var = range(5)

# 3. Mapping Type
dict_var = {"name": "Shivani", "age": 25, "city": "Patna"}

# 4. Set Types
set_var = {"apple", "banana", "cherry"}

frozenset_var = frozenset(["red" , "green", "blue"])

# 5. Boolean Types
bool_var = True

# 6. Binary Types
bytes_var = b"Hello"
bytearray_var = bytearray([65, 66, 67])  # ABC
memoryview_var = memoryview(b"Python")

# 7. Special Type
none_var = None 

variables = {
    "Integer": integer_var,
    "Float": float_var,
    "Complex": complex_var,
    "String": string_var,
    "List": list_var,
    "Tuple": tuple_var,
    "Range": range_var,
    "Dictionary": dict_var,
    "Set": set_var,
    "FrozenSet": frozenset_var,
    "Boolean": bool_var,
    "Bytes": bytes_var,
    "ByteArray": bytearray_var,
    "MemoryView": memoryview_var,
    "NoneType": none_var,
}

for name, value in variables.items():
    print(f"{name}: {value} (Type: {type(value)})")