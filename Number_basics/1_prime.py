a=int(input("Enter a number "))
for i in range (2,a):
    if a%i==0:
        print("The given number is not parime ")
        break
else:
    print("The given number is prime number ")