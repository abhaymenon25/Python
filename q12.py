x=int(input("Enter start:"))
y=int(input("Enter end:"))
def isprime(n):
    nof=0
    for i in range(2,n):
        if n%i==0:
            nof+=1
    return nof
for i in range(x,y+1):
    if isprime(i)==0:
        print(i)