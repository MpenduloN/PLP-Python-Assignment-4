with open("input.txt", "r") as file:
    text = file.read()

words = text.split()
word_count = len(words)
uppercase_text = text.upper()

with open("output.txt", "w") as file:
    file.write(uppercase_text)
    file.write(f"\nWord count: {word_count}\n")

print(uppercase_text)
print(f"The file contains {word_count} words.")

input("Press Enter to exit...")
