# Challenge: Create a program that reads a file and writes a modified version to a new file.

# Step 1: Write original text
with open("created.txt", "w") as file:
    file.write("Coding turns ideas into creations. Bugs are puzzles, and every program is extraordinary.")

# Step 2: Read, modify, and save to new file
with open("created.txt", "r") as file:
    modified = file.read().upper()

with open("modified.txt", "w") as file:
    file.write(modified)
