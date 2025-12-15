# Write your solution here
students= int(input("How many students on the course? "))
groups= int(input("Desired group size? "))

if((students%groups)!=0):
    formed= (students//groups)+1
else:
    formed= students/groups

print(f"Number of groups formed: {formed}")