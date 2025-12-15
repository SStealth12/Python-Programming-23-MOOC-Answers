# Write your solution here
def same_chars(string, first, second):
    length = len(string)-1
    
    if (first > length or second> length):
        return False

    if string[first]== string[second]:
        return True
    else:
        return False
# You can test your function by calling it within the following block
if __name__ == "__main__":
    print(same_chars("coder", 1, 2))