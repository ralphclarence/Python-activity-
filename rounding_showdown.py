import math

print("--- Task 3: Rounding Showdown ---")
value = -7.8

print(f"ceil -> {math.ceil(value)}")
print(f"floor -> {math.floor(value)}")
print(f"trunc -> {math.trunc(value)}")

# For negative numbers, floor() rounds down (more negative),
# but trunc() rounds toward zero
