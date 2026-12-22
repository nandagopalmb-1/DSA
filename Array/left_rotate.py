a=list(map(int,input("Enter the elements").split()))
temp=a[0]
print("Array before left rotation=",a)
for i in range(len(a)-1):
    a[i]=a[i]+1
a[len(a)-1]=temp
print("Array after left rotation ",a)

# or simply
# arr=arr[1:]+arr[:1]