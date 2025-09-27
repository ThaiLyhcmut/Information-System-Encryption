# Modular Arithmetic Problem
# Calculate:
# 11 ≡ x (mod 6)
# 8146798528947 ≡ y (mod 17)

# For 11 ≡ x (mod 6)
# We need to find the remainder when 11 is divided by 6
x = 11 % 6
print(f"11 ≡ {x} (mod 6)")

# For 8146798528947 ≡ y (mod 17)
# We need to find the remainder when 8146798528947 is divided by 17
y = 8146798528947 % 17
print(f"8146798528947 ≡ {y} (mod 17)")

# The solution is the smaller of the two integers
solution = min(x, y)
print(f"\nThe smaller value between x={x} and y={y} is: {solution}")