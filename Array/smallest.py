arr=list(map(int,input("Enter the elements of the array ").split()))
smallest=arr[0]
largest=arr[0]
for i in range(len(arr)):
    if arr[i]<smallest:
        smallest=arr[i]
    if arr[i]>largest:
        largest=arr[i]
print("The largest element in the array is ",largest)
print("The smallest element in the array is ",smallest)




#or simply
# m=min(arr)
# a=max(arr)
# print(m)
# print(a)