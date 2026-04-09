def add_binary(a, b):
    result = bin(int(a, 2) + int(b, 2))[2:]
    return result
a = "101"
b = "11"
print(add_binary(a, b))