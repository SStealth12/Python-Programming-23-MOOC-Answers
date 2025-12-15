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

def square(size, character):
    # You should call function line here with proper parameters
    ctr = 0
    while ctr < size:
        line(size, character)
        ctr += 1

# You can test your function by calling it within the following block
if __name__ == "__main__":
    square(5, "x")