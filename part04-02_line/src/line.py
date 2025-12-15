# Write your solution here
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


# You can test your function by calling it within the following block
if __name__ == "__main__":
    line(5, "x")