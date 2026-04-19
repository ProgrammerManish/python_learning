#WAP to find the largest of input 4 numbers.
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))
d = int(input("Enter the fourth number: "))

if(a>b and a>b and a>c and a>d):
    print("first is Greaterst number")
    print("number is",a)
elif(b>c and b>d):
    print("Second is the greatest number")
    print("number is ",b)
elif(c>d):
    print("Third is greatest number")
    print("number is ",c)
else:
    print("Fourth is Greatest Number")
    print("number is",d)