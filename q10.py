x=int(input("Enter start:"))
y=int(input("Enter end:"))
for i in range(x,y+1):
    if i%7==0 and i%5==0:
        print(i)