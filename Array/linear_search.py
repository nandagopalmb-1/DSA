a=[1,4,5,7,8,4,9,100]
n=int(input("Enter the element to be searched "))
for i in range(len(a)):
    if(a[i]==n):
        print(f"The element is found at {i}")