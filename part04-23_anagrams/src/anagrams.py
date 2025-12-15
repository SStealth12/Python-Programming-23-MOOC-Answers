# Write your solution here
def anagrams(first, second):
    first= sorted(first)
    second= sorted(second)

    return first==second