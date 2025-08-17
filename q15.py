l1=int(input("Enter l1:"))
l2=int(input("Enter l2:"))
l3=int(input("Enter l3:"))
if l1==l2==l3:
    print("Equilateral Triangle")
elif l1**2+l2**2==l3**2 or l2**2+l3**2==l1**2 or l1**2+l3**2==l2**2:
    print("Right Angled Triangle")
else:
    print("Don’t come in both categories")