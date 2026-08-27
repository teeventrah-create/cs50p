x, y, z = input().split()
x= int(x)
z= int(z)
if y == "+":
    print(x + z)
elif y == "-":
    print(x-z)
elif y== "*":
    print(x*z)
elif y== "/":
    if z == 0:
        print("Division by zero!")
    else:
        print(x/z)
    print(f"{answer: .1f}")

