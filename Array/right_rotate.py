arr=list(map(int,input("Enter the elements of the array ").split()))
temp=arr[len(arr)-1]
for i in range(len(arr)-1,0,-1):
    arr[i]=arr[i-1]
arr[0]=temp
print(arr)

#or simply
#arr[-1:]+arr[:-1]