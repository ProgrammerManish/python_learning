# WAP to search for a number X in tuple using loop
square = (1,4,9,16,25,36,49,64,81,100)
index = 0
while index < len(square):
    print(square[index])
    index += 1
# to find the x value in a loop.

n = (1,4,9,16,25,36,49,64,81,100)

x = 64

i = 0
while i < len(n):
    if(n[i] == x):
        print("FOUND at index", i)
    i +=1
    