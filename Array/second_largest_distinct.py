arr=list(map(int,input("Enter the elements of the array ").split()))
largest=arr[0]
second=0
for i in range(len(arr)):
    if(arr[i]>largest):
        second=largest
        largest=arr[i]
    elif(arr[i]<largest):
        if second is None or arr[i]>second:
            second=arr[i]
print("The second largest ",second)