with open("data.txt", "w") as f:
    f.write("Hello, this is Python file handling.\n")
    f.write("This is the second line.\n")
    f.write("Python is easy to learn.\n")
    f.write("We are learning file operations.\n")
    f.write("This is the fifth line.")

print("File created successfully!")
with open("data.txt", "r") as f:
    text = f.read()

lines = text.splitlines()
words = text.split()
characters = len(text)

print("Lines:", len(lines))
print("Words:", len(words))
print("Characters:", characters)