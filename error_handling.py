# Challenge: Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.

# Ask user for a filename
filename = input("Enter the filename to read: ")

try:
    # Try opening and reading the file
    with open(filename, "r") as file:
        print("File Content:")
        print(file.read())

except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except PermissionError:
    print(f"Error: You don't have permission to read '{filename}'.")
finally:
    print("File read attempt finished.")
