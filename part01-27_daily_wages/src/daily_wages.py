# Write your solution here
hourly_wage= float(input("Hourly wage: "))
hours= int(input("Hours worked: "))
day= input("Day: ")

daily_wage= hourly_wage*hours

if day == "Sunday":
    daily_wage*=2

print(f"Daily wages: {daily_wage} euros")