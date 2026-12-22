#first when we get 2 numbers,initalize the lcm as the bigger number becuase,the lcm will be greater or equal to the bigger number
#next check whether it is divible by both the number,if not..incremnet it ny 1 and then check again
a=int(input("Enter a number "))
b=int(input("Enter a number "))
lcm=max(a,b)
while True:
    if(lcm%a==0 and lcm%b==0):
        break
    lcm=lcm+1
print(f"The lcm of {a} and {b} is {lcm}")