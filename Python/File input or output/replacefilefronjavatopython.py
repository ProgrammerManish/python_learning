# WAP to replace all occurance of Java in practise set with Python.
with open("Practise.txt","r") as f:
    data = f.read()

new_data = data.replace("java","Python")
print(new_data)

with open("Practise.txt","w") as f:
    data = f.write(new_data)