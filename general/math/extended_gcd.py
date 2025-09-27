def extended_gcd(a, b):
    """
    Extended Euclidean Algorithm
    Returns (gcd, u, v) such that a*u + b*v = gcd(a, b)
    """
    if a == 0:
        return b, 0, 1

    gcd, u1, v1 = extended_gcd(b % a, a)
    u = v1 - (b // a) * u1
    v = u1

    return gcd, u, v

# Given values
p = 26513
q = 32321

# Find gcd and coefficients
gcd_result, u, v = extended_gcd(p, q)

print(f"p = {p}")
print(f"q = {q}")
print(f"gcd(p, q) = {gcd_result}")
print(f"u = {u}")
print(f"v = {v}")
print(f"Verification: {p} * {u} + {q} * {v} = {p * u + q * v}")
print(f"Expected: gcd({p}, {q}) = {gcd_result}")

# Since p and q are prime numbers, gcd(p, q) should be 1
print(f"\nSince p and q are prime numbers, gcd(p, q) = {gcd_result}")
print(f"The lower value between u={u} and v={v} is: {min(u, v)}")