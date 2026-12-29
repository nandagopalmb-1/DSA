a=[1,2,2,3,3,3,4,5,6,6,6]
temp=[]
max=0
element=0
for i in range(len(a)):
    if(a[i] not in temp):
        count=0
        for j in range(len(a)):
            if(a[i]==a[j]):
                count=count+1
        temp.append(a[i])
        if(max<count):
            max=count
            element=a[i]
        print(f"The number of occurence of {a[i]} is {count}")
print("The maximum frequency of n element is ",max)
print("The element with maximum frequency is ",element)
        
