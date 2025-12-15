# Write your solution here
def greatest_number(first, second, third):
    if first > second:
        if first > third:
            return first
        else: 
            return third
    elif second > third:
        return second
    else:
        return third



# You can test your function by calling it within the following block
if __name__ == "__main__":
    greatest = greatest_number(5, 4, 8)
    print(greatest)