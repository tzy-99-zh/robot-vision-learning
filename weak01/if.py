a = int(input("请输入边长"))
b = int(input("请输入边长"))
c = int(input("请输入边长"))
if a + b > c and b + c > a and a + c > b:
    if a == b and b == c:
        print(f"{a} {b} {c}构成等边三角形")
    elif a == b or b == c or a == c:
        print(f"{a} {b} {c}构成等腰三角形")
else:
    print(f"{a} {b} {c}不能构成三角形")