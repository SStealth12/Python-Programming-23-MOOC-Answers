# Write your solution here
list=[]
while True:
    print(f"The list is now {list}")
    response=input("a(d)d, (r)emove or e(x)it: ")

    if response=="d":
        if len(list)<1:
            list.append(1)
        else:
            list.append(list[-1]+1)        
    elif response=="r":
        list.remove(list[-1])
    elif response=="x":
        print("Bye!")
        break
    else:
        continue
