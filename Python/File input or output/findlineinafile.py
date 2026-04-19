# WAF to find in which line of the file does the word "learning" occurs first.Print -1 if word not founddef check_for_line():
def check_for_line():
    word = "Manish"
    data = True
    line_no = 1
    with open("practise.txt","r") as f:
        while data:
            data = f.readline()
            if(word in data):
                print("Found in line no.", line_no)
                return
            
            line_no += 1
    return -1
    
d = check_for_line()
if(d == -1):
    print("Not found",d)