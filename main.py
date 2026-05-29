a = 10
b = 20
if a < b:
    print("a меньше b")
else:
    if a > b:
        print("a больше b")
    else:
        print("a равно b")



for a in range(1, 100):
    if a % 2 == 0:
        print(f"{a} - четное число")
    else:
        print(f"{a} - нечетное число")