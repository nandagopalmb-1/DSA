arr=[1,2,3,4,5,5,5,6,7]
temp=[]
duplicate=[]
for i in range(len(arr)):
    if arr[i] not in temp:
        temp.append(arr[i])
    else:
        if(arr[i] not in duplicate):
         duplicate.append(arr[i])
print("The duplicate elements are ",duplicate)
print(temp)