n=int(input("Enter number:"))
m=n
s=0
while m!=0:
    r=m%10
    s+=r
    m=m//10
print("Sum of digits=",s)