#sum of cube of each digit equals to the original number
n=int(input("Enter a number "))
original=n
temp=0
while n>0:
    digit=n%10
    temp=temp+digit*digit*digit
    n=n//10
if(temp==original):
    print(f"{original} is a amstrong number ")
else:
    print(f"{original} is not a amstrong number ")


