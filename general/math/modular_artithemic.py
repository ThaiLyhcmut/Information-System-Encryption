def modexp(a, b, p):
  result = 1
  a = a % p
  while b > 0:
    # phan tich nhi phan
    if (b & 1) == 1:
      result = (result * a) % p
    b = b >> 1
    a = (a * a) % p
  return result

print(modexp(273246787654, 65536, 65537))

# 3 ^ 17 mode 17
# 17 = 16 + 1 = 10001 (bin)
# result = 1
# a = 3 % 17 = 3
# b = 17
# 1. b = 17 (10001) -> b & 1 = 1 -> result = (1 * 3) % 17 = 3
#    b = 17 >> 1 = 8 (1000)
#     a = (3 * 3) % 17 = 9
# 2. b = 8 (1000) -> b & 1 = 0 -> result = 3
#    b = 8 >> 1 = 4 (100)
#     a = (9 * 9) % 17 = 13
# 3. b = 4 (100) -> b & 1 = 0 -> result = 3
#    b =
# 4 >> 1 = 2 (10)
#     a = (13 * 13) % 17 = 16
# 4. b = 2 (10) -> b & 1 = 0 -> result = 3
#    b = 2 >> 1 = 1 (1)
#     a = (16 * 16) % 17 = 1
# 5. b = 1 (1) -> b & 1 = 1 -> result = (3 * 1) % 17 = 3
#    b = 1 >> 1 = 0 (0)
#     a = (1 * 1) % 17 = 1
# b = 0 -> ket thuc
# result = 3