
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

def mod_sqrt(a, p):
    """Trả về căn bậc hai của a mod p (nếu có)"""

    # Kiểm tra xem a có phải thặng dư bậc hai không (tiêu chuẩn Euler)
    # a^((p-1)/2) ≡ 1 (mod p) thì a là thặng dư bậc hai
    if modexp(a, (p-1)//2, p) != 1:
        return None

    # Tìm căn bậc hai bằng cách duyệt
    for i in range(1, p):
        if (i * i) % p == a:
            # Trả về căn nhỏ hơn trong hai căn i và p-i
            return min(i, p-i)
         
    
        


# Ví dụ:
p = 29
ints = [14, 6, 11]
for x in ints:
    roots = mod_sqrt(x, p)
    if roots:
        print(f"{x} có căn bậc hai: {roots}")
    else:
        print(f"{x} không có căn bậc hai mod {p}")
