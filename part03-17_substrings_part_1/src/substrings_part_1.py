# Write your solution here
string= input("Please type in a string: ")
limit= len(string)
count= 1

while count <= limit:
    print(string[0:count])
    count += 1