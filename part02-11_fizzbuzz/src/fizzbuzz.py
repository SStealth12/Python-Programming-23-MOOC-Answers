# Write your solution here
number= int(input("Number: "))
output=""
if not (number%3):
    output+="Fizz"
if not (number%5):
    output+="Buzz"

print(output)    