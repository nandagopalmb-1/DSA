arr=[1,2,3,3,4,4,4,5]
temp=[]
for i in range(len(arr)):
    if arr[i] not in temp:
        count=0
        for j in range(len(arr)):
            if(arr[i]==arr[j]):
                count=count+1
        print(f"The number of occurence of {arr[i]} is {count}")
    temp.append(arr[i])