arr=[]
temp=[]
n=int(input("Enter the number of elements "))
for i in range(n):
    element=int(input(f"Enter the {i} element"))
    arr.append(element)
arr.sort()
for i in range(n):
    if i==0 or arr[i]!=arr[i-1]:
        temp.append(arr[i])
print(temp)
