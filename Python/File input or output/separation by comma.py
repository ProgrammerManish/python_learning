# WAP to perform separation by comma from a file containing numbers, separated by commas and print the count of even number
with open("practise.txt1","w") as f:
    f.write("1, 22, 35, 65,41,44, 89,90,100")


with open("practise.txt1","r") as f:
    data = f.read()
    print(data)

    num = ""
    for i in range(len(data)):
        if (data[i] == ","):
            print(int(num))
            num=""
        else:
            num += data[i]