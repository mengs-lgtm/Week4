# Step 1: Create input.txt and write at least five lines of text
with open("input.txt", "w") as f:
    f.write("Python is a powerful programming language.\n")
    f.write("It is widely used in data science.\n")
    f.write("Machine learning relies heavily on Python.\n")
    f.write("Python is also great for web development.\n")
    f.write("Many developers love Python for its simplicity.\n")

# Step 2: Read the contents of input.txt
with open("input.txt", "r") as f:
    content = f.read()

# Step 3: Count the number of words
word_count = len(content.split())

# Step 4: Convert all text to uppercase
processed_text = content.upper()

# Step 5: Write processed text and word count to output.txt
with open("output.txt", "w") as f:
    f.write(processed_text)
    f.write("\n\n")
    f.write(f"Word Count: {word_count}\n")

# Step 6: Print success message
print("✅ Success! The file 'output.txt' has been created with processed content.")
