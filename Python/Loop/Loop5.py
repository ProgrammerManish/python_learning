#WAP to search for a number x in tuple using loop
tup=(1,4,9,16,25,36,49,64,81,100)
x = int(input("Enter a number to search: "))
# i=0
# Flag = True
# while(i<len(tup)):
#     if x == tup[i]:
#         print("Element X is found at position :",i)
#         Flag= False
#     i= i+1
# if (Flag == True):
#     print("Element {}is not present", x)
y=0
for i in range(0,len(tup),1):
    if x == tup[i]:
        y = 1
        print("Element X found at Position:",i)
        break
if(y==0):
    print("element X not found")