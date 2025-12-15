# Write your solution here
def chessboard(times):
    i = 0
    while i < times:
        j = 0
        while j < times:
            print((i + j + 1) % 2, end="")
            j += 1
        print()
        i += 1

# Testing the function
if __name__ == "__main__":
    chessboard(3)
