# Write your solution here
numbers=[]
times= int(input("How many items: "))
for ctr in range(times):
    number=int(input(f"Item {ctr+1}: "))
    numbers.append(number)
print(numbers)