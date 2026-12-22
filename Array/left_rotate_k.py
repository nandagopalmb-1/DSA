a=list(map(int,input("Enter the elements of the array ").split()))
n=len(a)
k=int(input("Enter the number of times to rotate "))
k=k%n
for j in range(k):
    temp=a[0]
    for i in range(n-1):
        a[i]=a[i+1]
    a[n-1]=temp
print(f"The array after {k} left rotaions is ",a)


# or 
# arr[k:]+arr[:k]