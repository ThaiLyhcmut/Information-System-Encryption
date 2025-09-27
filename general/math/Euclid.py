# g*d mode p = 1
# find d = g^-1 mode p
# g*d + p*k = gcd(g,p) = 1
# find d, k
# only work when gcd(g,p) = 1
def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y
def nghich_dao(a, b):
    gcd, x, y = extended_gcd(a, b)
    if (gcd != 1):
        print("error problem")
    return x % b

print(nghich_dao(3, 13))
# Test with a=3, b=11
# find d such that 3*d mod 11 = 1
# 3*d + 11*k = 1
# extended_gcd(3,11) => gcd,x1,y1 = extended_gcd(2, 3) => gcd, x1,y1 = extended_gcd(1, 2) => gcd,x1,y1 = extended_gcd(0,1) => return 1,0,1
# =>  gcd,x1,y1 = 1, 0, 1 => x = 1 - (2 // 1) * 0 = 1, y = 0 => return 1,1,0
# => gcd,x1,y1 = 1, 1, 0 => x = 0 - (3 // 2) * 1 = -1, y = 1 => return 1,-1,1
# => gcd,x1,y1 = 1, -1, 1 => x = 1 - (11 // 3) * -1 = 4, y = -1 => return 1,4,-1
