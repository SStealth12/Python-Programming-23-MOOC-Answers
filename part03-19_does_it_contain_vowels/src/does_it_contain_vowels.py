# Write your solution here
string= input("Please type in a string: ")
vowels= "aeo"
count=0
while count< len(vowels):
    if vowels[count] in string:
        print(f"{vowels[count]} found")
    else:
        print(f"{vowels[count]} not found")
    count+=1