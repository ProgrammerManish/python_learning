#WAP to check if a list contains palindrome of elements
a = [1,2,3,2,1]
b = a.copy()
b.reverse()
if (a==b):
    print(a, " list is a palindrome")
else:
    print(a, "list is not a palindrome")


