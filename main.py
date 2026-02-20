our_file = "story.txt"
ho = "\nHe is honest, truthful an kind hearted."

with open(our_file, "r") as file:
        contents = file.read()
        words = contents.split()
        w_count = len(contents)

try:
    print(f"The total number of words in the file story.txt is",w_count)

except FileNotFoundError as error:
    print(error, "This file cannot be found")



with open("notes.txt", "w") as file:
    for j in range (1, 6):
        line = input(f"Enter line {j}: ")
        file.write(line + "\n")
    print("All lines have been saved to notes.txt")

import calculator


num1 = 20
num2 = 10

print(f"Addition: {calculator.add_nums(num1, num2)}")
print(f"Subtraction: {calculator.subtract_nums(num1, num2)}")
print(f"Multiplicaton: {calculator.multiply_nums(num1, num2)}")
print(f"Division: {calculator.divide_nums(num1, num2)}")




