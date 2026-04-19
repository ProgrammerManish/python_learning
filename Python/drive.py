# WAP to to print person is eligible to drive of age is less 80 and greater than 18, print otherwise not eligilbe to drive
age = int(input("Enter the age : "))
if( age >= 18 ):
    if( age <= 80):
        print("Person is eligible to drive")
    else:
        print("Person is not eligible to drive")
else:
    print("Person is below the age of 18 and not eligible to drive")