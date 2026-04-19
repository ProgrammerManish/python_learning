# WAP to replace all occurance of java with python in practise.txt file
with open ("practise.txt", "r") as f:
    data = f.read()
new_data = data.replace("java", "python")

with open ("practise.txt", "w") as f:
    f.write(new_data)



