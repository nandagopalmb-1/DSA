arr = [16, 17, 4, 3, 5, 2]
leader=[]
for i in range(len(arr)):
        is_leader=True
        for j in range(i+1,len(arr)):
            if(arr[i]<arr[j]):
                is_leader=False
                break
        if(is_leader==True):
             leader.append(arr[i])
print("The leaders of the array is ",leader)