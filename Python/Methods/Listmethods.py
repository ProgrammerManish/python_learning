# WAP to enter a list and find the results of all methods of lists i.e. Mutable
Price = [1,2,23,99,20,199,20]
print(Price[3]) # To find the value at index 3
print(len(Price)) # To find the length of the list.
print(Price[:3]) # To slicing the No. Present in the list
print(Price.count(20))
Price.reverse()
print(Price)
Price.remove(20)
print(Price)
Price.append(45) # Add a no in the end of the given list.
print(Price)
Price.insert(3,699) # Insert a no. in the given position.
print(Price)
Price.sort() # To give the no in ascending order in a list.
print(Price)
Price.sort(reverse = True) # To give the no in descending order in a list.
print(Price)