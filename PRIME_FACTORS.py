def prime_factors(n):
    factors=[]
    i=2
    while i<=n:
        while n%i==0:
            factors.append(i)
            n//=i
        i+=1
    return factors

def gcd_prime_factorization(a,b):
    f1=prime_factors(a)
    f2=prime_factors(b)

    gcd=1
    for factor in f1:
        if factor in f2:
            gcd*=factor
            f2.remove(factor)
    return gcd 

#main
x=int(input("Enter First Number:"))
y=int(input("Enter Second Number:"))
print("GCD Using Prime Factorization:",gcd_prime_factorization(x,y))