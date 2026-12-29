a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

x, y = a, b

while y != 0:
    x, y = y, x % y

gcd = x

if gcd != 0:
    lcm = abs(a * b) // gcd
else:
    lcm = 0

print("GCD:", gcd)
print("LCM:", lcm)