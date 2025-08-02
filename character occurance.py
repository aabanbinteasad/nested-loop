
string = input("Enter a string: ")

character = input("Enter a character to find its occurrence: ")
i = 0

count = 0

while (i < len(string)):

    if (string[i] == character):

        count = count + 1 

    i = i + 1

print("the total number of times, character", character, "has occcured = ", count)