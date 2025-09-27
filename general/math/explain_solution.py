def modexp(a, b, p):
    """Tính a^b mod p hiệu quả"""
    result = 1
    a = a % p
    while b > 0:
        if (b & 1) == 1:
            result = (result * a) % p
        b = b >> 1
        a = (a * a) % p
    return result

def giai_chi_tiet():
    p = 29
    ints = [14, 6, 11]

    print("=== KIỂM TRA TỪNG SỐ ===\n")

    for x in ints:
        print(f"Kiểm tra {x}:")

        # Bước 1: Dùng tiêu chuẩn Euler
        euler_test = modexp(x, (p-1)//2, p)
        print(f"  {x}^14 mod 29 = {euler_test}")

        if euler_test == 1:
            print(f"  → {x} CÓ căn bậc hai!")

            # Bước 2: Tìm căn bằng cách duyệt
            print(f"  Tìm a sao cho a² ≡ {x} (mod 29):")
            roots = []
            for a in range(1, p):
                if (a * a) % p == x:
                    roots.append(a)
                    print(f"    {a}² = {a*a} ≡ {x} (mod 29) ✓")

            if roots:
                print(f"  Hai căn là: {roots[0]} và {roots[1]}")
                print(f"  Căn nhỏ hơn: {min(roots)}")
                print(f"  ĐÁP ÁN: {min(roots)}\n")
        else:
            print(f"  → {x} KHÔNG có căn bậc hai\n")

    print("\n=== GIẢI THÍCH TẠI SAO ===")
    print("• Trong Fp* (1 đến p-1), chính xác 1/2 số là thặng dư")
    print("• Mỗi thặng dư có đúng 2 căn: a và p-a")
    print("• Ví dụ: 8² ≡ 21² ≡ 6 (mod 29)")
    print("  Vì 21 = 29 - 8")

giai_chi_tiet()