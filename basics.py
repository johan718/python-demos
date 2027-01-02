# Arithmetic operations
print("\nArithmetic operations:\n")
x = 42
print(f"x = {x}")

y: int = 55
print("y =", y, "!")

print("2 + 4 * 3 = " + str(2 + 4 * 3))

# print("2 + 4 * 3 = " + 2 + 4 * 3) # TypeError: can only concatenate str (not "int") to str

x = 7
y = 5
print(f"\nx = {x}")
print(f"y = {y}")
print(f"x // y = {x // y}")  # Integer division
print(f"divmod(x, y) = {divmod(x, y)}")  # Returns a tuple (quotient, remainder)

z = 3.5
print(f"\nz = {z}")
print(f"round(z) = {round(z)}")  # Rounds to the nearest even integer
z = 2.5
print(f"z = {z}")
print(f"round(z) = {round(z)} (Banker's Rounding)")  # Rounds to the nearest even integer
z = 2.015
print(f"z = {z}")
print(f"round(z, 2) = {round(z, 2)}")  # Rounds to the nearest even integer

# Bitwise operations
print("\nBitwise operations:\n")
a = 0b1010  # Binary representation of 10
b = 0b1100  # Binary representation of 12
print(f"a = {a} (binary: {bin(a)})")
print(f"b = {b} (binary: {bin(b)})")
print(f"a & b = {a & b} (binary: {bin(a & b)})")  # Bitwise AND
print(f"a | b = {a | b} (binary: {bin(a | b)})")  # Bitwise OR
print(f"a ^ b = {a ^ b} (binary: {bin(a ^ b)})")  # Bitwise XOR

# Logical operations
print("\nLogical operations:\n")
a = True
b = False
print(f"a = {a}")
print(f"b = {b}")
print(f"a and b = {a and b}")  # Logical AND
print(f"a or b = {a or b}")    # Logical OR
print(f"not a = {not a}")      # Logical NOT