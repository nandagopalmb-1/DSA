#In an arithmetic series, we add the same number each time.
a=int(input("Enter the starting number "))
d=int(input("Enter the common difference "))
n=int(input("Enter the number if terms "))
for i in range(n):
    print(a)
    a=a+d
