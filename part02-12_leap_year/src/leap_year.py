# Write your solution here
year= int(input("Please type in a year: "))
if not (year%4):
    if not (year%100):
        if not (year%400):
            print("That year is a leap year.")
        else:
            print("That year is not a leap year.")
    else:
        print("That year is a leap year.")        
else:
    print("That year is not a leap year.")