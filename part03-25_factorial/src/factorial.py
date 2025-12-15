# Write your solution here
while True:
    number=int(input("Please type in a number:"))
    if number >0:
        counter=1
        factorial=1
        while counter <= number:
            factorial *= counter
            counter+=1
        print(f"The factorial of the number {number} is {factorial}")
    else:
        print("Thanks and bye!")
        break