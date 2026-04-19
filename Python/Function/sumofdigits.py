# WAP to enter a number and find the sum of digits using  while loop
# num = int(input("enter a number: "))
# sum = 0
# while num > 0:
#     sum = sum + num%10
#     num = num//10
#     print("checking the value is :",num)

# print("sum = ",sum)

# WAP to enter a number and find the sum of digits using  while recursion

# num = int(input("enter a number: "))
# sum = 0
def sumofdigit(n):
    if n == 0:
        return 0
    return n%10 + sumofdigit(n//10)
val = sumofdigit(234)
print(val)