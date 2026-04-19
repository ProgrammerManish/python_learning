# WAP to print the element of the list in single line(use list as a parameter
animal = ["dog","cat","elephant","cow","lion"]
def mammal_name(n): #def keyword is used to declare  user defined function
    for i in range(0,len(n),1):#(starting value,ending value,step value) is a parameter of range fucntion.
        print(n[i], end = " ") # n[i] is a parameter of print i.e built in function.
    print()

mammal_name(animal) # Fuction calling statement.
