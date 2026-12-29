#majority element is the element in an array that occurs more than n/2 times
arr=[1,2,3,3,3,3,3,3,4,4,5]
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
            print(f"Element {arr[i]} is a majority element")
