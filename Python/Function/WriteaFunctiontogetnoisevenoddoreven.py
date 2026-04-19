# Write a function to input one parameter as num return a string odd or even.

num = int(input("Enter a number: "))

def evenOdd(value):
    if(value%2 ==0):
        return "even"
    else:
        return "odd"
a = evenOdd(num)
print(a)

