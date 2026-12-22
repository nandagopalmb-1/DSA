arr=list(map(int,input("Enter the elements of the array ").split()))
n=len(arr)
k=int(input("Enter the number of times to rotate "))
arr=arr[-k:]+arr[:-k]
print(arr)