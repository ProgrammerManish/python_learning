# WAP to ener a number and find its reverse using a loop

# num = int(input("enter a number: "))
# reverse = 0
# while num > 0:
#     reverse = num*10 + num%10
#     num = num//10
# print(f"Reverse of a {num} is: ",reverse)

# WAP to ener a number and find its reverse using a recursion

def reverse(n, rev=0):
    if n==0:
        return rev
    return reverse(n // 10, rev * 10 + n % 10)

print(reverse(239))
