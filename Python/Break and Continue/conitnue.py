# WAP# Next no. will not get printed

n = (1,4,9,16,25,36,49,64,81,100)

x = 81

i = 0
while i < len(n):
    if(i % 2 != 0):
        print(n[i])
        i += 1
        continue # after continue statement or keyword all statement/line after continue are skipped.
    i += 1
