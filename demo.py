arr=[1,2,3,3,3,3,3,3,4,5,5,5,5]
count=0
temp=[]
for i in range(len(arr)):
    if arr[i] not in temp:
        count=0
        for j in range(len(arr)):
            if(arr[i]==arr[j]):
                count=count+1
        temp.append(arr[i])
        if(count>len(arr)/2):
            print(f"{arr[i]} is the majority element ")