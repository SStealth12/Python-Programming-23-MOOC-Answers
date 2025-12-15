# Write your solution here
number=int(input("Please type in a number: "))
multiplier=1
multiplicand=1

while multiplier<= number:
    while multiplicand<= number:
        print(f"{multiplier} x {multiplicand} = {multiplier*multiplicand}")
        multiplicand+=1
    multiplicand=1
    multiplier+=1