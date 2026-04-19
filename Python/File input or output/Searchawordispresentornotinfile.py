# WAP to search a word present in the file or not like the "learning".
word = "learning"
with open("practise.txt","r") as f:
    data = f.read()
    # if(data.find(word))
    #if(data.find(word) != -1): #this can be used or
    if(word in data):
        print("found")
    else:
        print("not found")

#WAFunction to convert the above file into a function.
def Check_for_word():
    word = "xlearning"
    with open("practise.txt","r") as f:
        data = f.read()
    # if(data.find(word))
        if(data.find(word) != -1):
            print("found")
        else:
            print("not found")
Check_for_word()