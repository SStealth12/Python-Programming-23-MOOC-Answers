# Copy here code of line function from previous exercise
def line(integer, string):
    output=""
    ctr=0
    while ctr< integer:
        if len(string)>1:
            output += string[0]
        elif len(string)==0:
           output += "*"
        else:
            output += string
        ctr+=1
    
    print(output)
def triangle(size):
    # You should call function line here with proper parameters
    ctr=1
    while ctr<=size:
        line(ctr, "#")
        ctr+=1

# You can test your function by calling it within the following block
if __name__ == "__main__":
    triangle(5)
