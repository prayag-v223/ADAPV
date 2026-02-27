def gcd_consecutive(a,b):
    t=min(a,b)
    while t>0:
        if a%t ==0 and b%t ==0:
            return t
        t-=1

#main
x=int(input("Enter First Number:"))
y=int(input("Enter Second Number:"))
print("GCD Using Consecutive Integer Checking:",gcd_consecutive(x,y))