arr=[]
n=int(input("Enter the number of elements "))
for i in range(n):
    element=int(input("Enter the array elements "))
    arr.append(element)
for i in range(1,n+1):
    if i not in arr:
        print(f"{i} is not in the array ")