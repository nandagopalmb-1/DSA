arr=[]
temp=[]
n=int(input("Enter the number of elements "))
for i in range(n):
    element=int(input("Enter the element of the array "))
    arr.append(element)
for i in range(n):
    for j in range(i+1,n):
        if(arr[i]==arr[j]):
            temp.append(arr[j])
print("The duplicate elements are ",temp)