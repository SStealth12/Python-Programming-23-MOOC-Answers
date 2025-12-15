# Write your solution here
story=""
previous_word=""
while True:
    response = input("Please type in a word: ")
    if response == "end" or previous_word==response:
        break
    else:
        story= story + response + " "
        previous_word= response
print(story) 