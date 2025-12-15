# Write your solution here
list=[]
sorted_list=[]
while True:
    number=int(input("New item: "))
    if number==0:
        print("Bye!")
        break
    else:
        list.append(number)
        sorted_list.append(number)
        sorted_list.sort()
        print(f"The list now: {list}")
        print(f"The list in order: {sorted_list}")