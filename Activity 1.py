print("Half Star Pyramid Pattern Generator")
n=int(input("Enter the number of rows you want your pyramid to be: "))
for i in range(n):
    for j in range(i+1):
        print("*",end="")
    print()