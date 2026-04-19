# WAF to to check for line in which data is present.
def check_for_line():
    word = "Python"
    data = True
    line_no = 1
    with open("practise.txt","r") as f:
        while data:
            data = f.readline()
            if(word in data):
                print(line_no)
                return
            
            line_no += 1
    return -1
check_for_line()