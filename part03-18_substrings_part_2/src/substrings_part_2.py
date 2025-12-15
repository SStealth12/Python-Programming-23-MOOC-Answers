# Write your solution here
string= input("Please type in a string: ")
count= len(string) -1

while count >= 0:
    print(string[count:])  
    count -= 1
