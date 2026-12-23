arr=list(map(int,input("Enter the elements of the array ").split()))
rev=[]
for i in range(len(arr)-1,-1,-1):
    rev.append(arr[i])
print("The array after reverse=",rev)