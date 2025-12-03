# File Read & Write Challenge 🖋️

# Read from input.txt
with open("input.txt", "r") as file:
    content = file.read()

# Modify content (example: convert to uppercase)
modified_content = content.upper()

# Write to output.txt
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("✅ Success! Modified content written to output.txt")


# Error Handling Lab 🧪

filename = input("Enter the filename to read: ")

try:
    # Try to open and read the file
    with open(filename, "r") as file:
        content = file.read()

    # Modify content (example: reverse text)
    modified_content = content[::-1]

    # Write to a new file
    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("✅ Success! Modified content written to output.txt")

except FileNotFoundError:
    print("❌ Error: The file does not exist.")
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"❌ Unexpected error: {e}")






