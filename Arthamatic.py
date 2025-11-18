# 1) ARITHMETIC OPERATORS
# Used to perform basic math operations.
a = 20
b = 30

print("=== Arithmetic Operators ===")
print("a =", a, "| b =", b)
print("Addition (a + b):", a + b)           # 50
print("Subtraction (a - b):", a - b)        # -10
print("Multiplication (a * b):", a * b)     # 600
print("Division (a / b):", a / b)           # 0.6666666666666666 (float)
print("Floor Division (a // b):", a // b)   # 0 (integer division)
print("Modulus (a % b):", a % b)            # 20 (remainder)
print("Exponent (a ** b):", a ** b)         # very large number
print()

# 2) COMPARISON OPERATORS
# Compare two values and return True/False.
c = 30
d = 40

print("=== Comparison Operators ===")
print("c =", c, "| d =", d)
print("Equal to (c == d):", c == d)                 # False
print("Not equal to (c != d):", c != d)             # True
print("Greater than (c > d):", c > d)               # False
print("Less than (c < d):", c < d)                  # True
print("Greater or equal (c >= d):", c >= d)         # False
print("Less or equal (c <= d):", c <= d)            # True
print()

# 3) ASSIGNMENT OPERATORS
# Assign and update values in-place.
e = 100  # start value
print("=== Assignment Operators ===")
print("Start e:", e)

e += 100  # 200
print("e += 100:", e)

e -= 100  # 100
print("e -= 100:", e)

e *= 100  # 10000
print("e *= 100:", e)

e /= 5    # 2000.0
print("e /= 5:", e)

e //= 100  # 20.0 (note: still float after previous division)
print("e //= 100:", e)

e %= 3     # 2.0
print("e %= 3:", e)

e **= 10   # huge float
print("e **= 10:", e)
print()

# 4) LOGICAL OPERATORS
# Combine boolean conditions. Result is True or False.
print("=== Logical Operators ===")
x = 100
v = 50
print("x =", x, "| v =", v)
print("x % 20 == 0 and v % 20 == 0:",
      x % 20 == 0 and v % 20 == 0)  # True and False -> False
print("x % 20 == 0 or v % 20 == 0:",
      x % 20 == 0 or v % 20 == 0)   # True or False -> True
print("not (x % 20 == 0):", not (x % 20 == 0))      # not True -> False
print("not (v % 20 == 0):", not (v % 20 == 0))      # not False -> True
print()

# 5) MEMBERSHIP OPERATORS
# Check if a value exists inside a sequence (list, string, tuple, set).
print("=== Membership Operators ===")
numbers = [10, 20, 30, 40, 50]
print("numbers:", numbers)
print("20 in numbers:", 20 in numbers)          # True
print("100 in numbers:", 100 in numbers)        # False
print("30 not in numbers:", 30 not in numbers)  # False
print("200 not in numbers:", 200 not in numbers)# True

name = "kamaal"
print("name:", name)
print("'k' in name:", 'k' in name)              # True
print("'z' in name:", 'z' in name)              # False

t = (1, 2, 3, 4)
print("tuple t:", t)
print("3 in t:", 3 in t)                        # True
print("5 not in t:", 5 not in t)                # True
print()

# 6) IDENTITY OPERATORS
# Check whether two variables point to the SAME object in memory.
print("=== Identity Operators ===")
a1 = 10
b1 = 10
list1 = [1, 2, 3]
list2 = [1, 2, 3]

print("a1 is b1:", a1 is b1)                    # True (small ints are interned)
print("list1 == list2:", list1 == list2)        # True (same contents)
print("list1 is list2:", list1 is list2)        # False (different objects)

# After aliasing (pointing to the same list)
list3 = list2
print("list3 is list2:", list3 is list2)        # True (same object)
print("list3 is not list2:", list3 is not list2)# False
print()

# 7) BITWISE OPERATORS
# Work at the binary level (on integers).
print("=== Bitwise Operators ===")
a = 10  # 0b1010
b = 4   # 0b0100
print("a =", a, f"(bin {a:04b})")
print("b =", b, f"(bin {b:04b})")

# AND
and_result = a & b          # 0b1010 & 0b0100 = 0b1000 = 8
print("a & b =", and_result, f"(bin {and_result:04b})")  # 8

# OR
or_result = a | b           # 0b1110 = 14
print("a | b =", or_result, f"(bin {or_result:04b})")    # 14

# XOR
xor_result = a ^ b          # 0b1110 = 14
print("a ^ b =", xor_result, f"(bin {xor_result:04b})")  # 14

# NOT (two's complement)
not_result = ~a             # ~10 = -(10 + 1) = -11
print("~a =", not_result)

# Left Shift
lshift = a << 2             # 0b1010 << 2 = 0b101000 = 40
print("a << 2 =", lshift, f"(bin {lshift:06b})")

# Right Shift
rshift = a >> 2             # 0b1010 >> 2 = 0b0010 = 2
print("a >> 2 =", rshift, f"(bin {rshift:04b})")
print()

# ----------------------------------------------------------
# END OF FILE
# ----------------------------------------------------------
