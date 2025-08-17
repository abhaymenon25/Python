n=int(input("Enter no:"))
nof=0
for i in range(2,n):
    if n%i==0:
        nof+=1
if nof==0:
    print(n,"is prime")
else:
    print(n,"is not prime")