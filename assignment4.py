# Program: File Reader and Modifier for "PLP Python.txt"

input_file = "PLP Python.txt"
output_file = "PLP Python_modified.txt"

print("Welcome to the File Modifier Program!")
print("Choose what kind of modification you want to apply:")
print("1. Convert text to UPPERCASE")
print("2. Convert text to lowercase")
print("3. Replace a word or phrase")
print("4. Remove punctuation")

choice = input("Enter your choice (1/2/3/4): ").strip()

try:
    # Read the original content
    with open(input_file, 'r', encoding='utf-8') as infile:
        content = infile.read()

    # Modify based on user's choice
    if choice == "1":
        modified_content = content.upper()
    elif choice == "2":
        modified_content = content.lower()
    elif choice == "3":
        old_word = input("Enter the word or phrase to replace: ")
        new_word = input("Enter the new word or phrase: ")
        modified_content = content.replace(old_word, new_word)
    elif choice == "4":
        import string
        modified_content = content.translate(str.maketrans('', '', string.punctuation))
    else:
        print("Invalid choice. No changes made.")
        modified_content = content

    # Write the modified version to a new file
    with open(output_file, 'w', encoding='utf-8') as outfile:
        outfile.write(modified_content)

    print(f"\n Done! The modified file has been saved as '{output_file}'.")

except FileNotFoundError:
    print("The file 'PLP Python.txt' was not found. Please make sure it exists.")
except Exception as e:
    print(f"An error occurred: {e}")


# Ask the user for a filename
filename = input("Enter the name of the file you want to read: ").strip()

try:
    # Try to open and read the file
    with open(filename, 'r', encoding='utf-8') as file:
        content = file.read()
        print("\n File content:\n")
        print(content)

except FileNotFoundError:
    print(f" Error: The file '{filename}' was not found. Please check the name and try again.")

except PermissionError:
    print(f" Error: You don't have permission to read '{filename}'.")

except UnicodeDecodeError:
    print(f" Error: The file '{filename}' cannot be read using UTF-8 encoding.")

except Exception as e:
    print(f" Unexpected error: {e}")

else:
    print("\n File read successfully!")
