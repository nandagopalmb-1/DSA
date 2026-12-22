arr=list(map(int,input("Enter the elements of the array ").split()))
temp=[]
for i in range(len(arr)):
    if(arr[i]!=0):
        temp.append(arr[i])
for i in range(len(temp)):
    arr[i]=temp[i]
for i in range(len(temp),len(arr)):
    arr[i]=0
print("The array after moving zeroes to end is ",arr)