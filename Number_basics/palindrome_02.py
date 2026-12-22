n=int(input("Enter a numbe "))
original=n
rev=0
while(n>0):
    digit=n%10
    rev=rev*10+digit
    n=n//10
if(rev==original):
    print("Teh given number is a palindrome ")
else:
    print("The given number is not a palindrome ")