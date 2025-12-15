# Copy here code of line function from previous exercise and use it in your solution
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

def triangle(size,string):
    ctr=1
    while ctr<=size:
        line(ctr, string)
        ctr+=1

def shape(triangle_size, triangle_character, line_size, line_character):
    triangle(triangle_size, triangle_character)

    ctr=0
    while ctr<line_size:
        line(triangle_size, line_character)
        ctr+=1

# You can test your function by calling it within the following block
if __name__ == "__main__":
    shape(5, "x", 2, "o")