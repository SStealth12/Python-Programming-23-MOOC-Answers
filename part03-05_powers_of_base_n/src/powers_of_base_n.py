# Write your solution here
exponent=0
limit= int(input("Upper limit: "))
base= int(input("Base: "))
while (base**exponent <= limit):
    print(base**exponent)
    exponent+=1