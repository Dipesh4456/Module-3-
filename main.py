#conditional statements
# Ask the user for the length of the zander
length = float(input("Enter the length of the zander in centimeters: "))
# Size limit for a zander
size_limit = 42
# Check if the fish meets the size requirement
if length < size_limit:
    difference = length - size_limit
    print("The zander is below the size limit.")
    print(f"Release the fish back into the lake.")
    print(f"It is {difference:.1f} centimeters below the size limit.")
else:
    print("The zander meets the size limit.You may keep the fish")


# Ask the user for the cabin class
cabin_class = input("Enter the cabin class (LUX, A, B, C): ")
# Convert input to uppercase to make the program case-insensitive
cabin_class = cabin_class.upper()
# Check the cabin class and print the description
if cabin_class == "LUX":
    print("Upper-deck cabin with a balcony.")
elif cabin_class == "A":
    print("Above the car deck, equipped with a window.")
elif cabin_class == "B":
    print("Windowless cabin above the car deck.")
elif cabin_class == "C":
    print("Windowless cabin below the car deck.")
else:
    print("Invalid cabin class.")


