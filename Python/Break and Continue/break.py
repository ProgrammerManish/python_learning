# Break keyword is used to terminate the loop.
# means loop will stop there only where it will found the value
# Next no. will not get printed

n = (1,4,9,16,25,36,49,64,81,100)

x = 81

i = 0
while i < len(n):
    if(n[i] == x):
        print("Found the Number at index: ",i)
        break
    else:
        print("Not Found")
    i += 1