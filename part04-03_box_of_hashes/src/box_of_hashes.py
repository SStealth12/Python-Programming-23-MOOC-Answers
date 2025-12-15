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

def box_of_hashes(height):
    # You should call function line here with proper parameters
    ctr=0
    while ctr<height:
        line(10, "#")
        ctr+=1

# You can test your function by calling it within the following block
if __name__ == "__main__":
    box_of_hashes(5)
