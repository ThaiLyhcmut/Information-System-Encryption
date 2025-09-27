def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# Test with a=12, b=8
test_a, test_b = 12, 8
test_result = gcd(test_a, test_b)
print(f"GCD({test_a}, {test_b}) = {test_result}")

# Calculate for a=66528, b=52920
a, b = 66528, 52920
result = gcd(a, b)
print(f"GCD({a}, {b}) = {result}")