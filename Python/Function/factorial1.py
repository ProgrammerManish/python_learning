# WAP to find the factorial of a number using recurssion.
# num = int(input("enter a number: "))
# def cal_fact(n):
#     fact = 1
#     for i in range(1, n+1):
#         fact *= i
#     print(fact)

# cal_fact(num)

num = int(input("enter a number: "))
def cal_fact(n):
    fact = 1
    if (n == 0):
        return 1
    return n*fact(n-1)

print(fact(num))