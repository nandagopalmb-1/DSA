arr=[1,2,3,4,5,6]
target=int(input("Enter the target number "))
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if(arr[i]+arr[j]==target):
            print("Elements=",arr[i],arr[j])