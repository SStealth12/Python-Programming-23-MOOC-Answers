# Write your solution here
year= int(input("Year: "))
next_leap_year= year+1
while True:
    if not (next_leap_year%4):
        if not (next_leap_year%100):
            if not (next_leap_year%400):
                break
            else:
                next_leap_year+=1
        else:
            break        
    else:
        next_leap_year+=1
print(f"The next leap year after {year} is {next_leap_year}")