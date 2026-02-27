def gcd_euclid(a,b):
    while b != 0:
        a,b = b,a%b
    return a

#main
x=int(input("Enter First Number:"))
y=int(input("Enter Second Number:"))
print("GCD Using Euclids Algorithm:",gcd_euclid(x,y))
