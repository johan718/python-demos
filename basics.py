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

# Conditional expressions
print("\nConditional expressions:\n")
a = 12 
b = 10
print(f"a = {a}")
print(f"b = {b}")

if a < b:
    pass
else:
    print(f"{a} is not less than {b}")

b = 15
print(f"\na = {a}")
print(f"b = {b}")
maxvalue = a if a > b else b
print(f"maxvalue = {maxvalue}")

suffix = '.html'
print(f"\nsuffix = {suffix}")

if suffix == '.html':
    content_type = 'text/html'
elif suffix == '.jpg':
    content_type = 'image/jpeg'
elif suffix == '.png':
    content_type = 'image/png'
else:
    raise RuntimeError(f"Unknown suffix: {suffix!r}")

print(f"content_type = {content_type}")

x = 0
print(f"\nx = {x}")
print("Entering the while loop:")
while (x := x + 1) < 10:
    if x == 5:
        print(f"x = {x} (skipping this iteration)")
        continue
    elif x == 8:
        print(f"x = {x} (breaking the loop)")
        break
    print(f"x = {x}")
print("Done")
