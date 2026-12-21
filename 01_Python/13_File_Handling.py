# 1. Create and Write a File
file = open("sample.txt", "w")
file.write("Hello Python\n")
file.write("Learning File Handling\n")
file.close()

# 2. Read Entire File
file = open("sample.txt", "r")
print("File Content:", file.read())
file.close()

# 3. Read One Line
file = open("sample.txt", "r")
print("First Line:", file.readline())
file.close()


# 4. Read All Lines as a List
file = open("sample.txt", "r")
print("Lines:", file.readlines())
file.close()

# 5. Append Data
file = open("sample.txt", "a")
file.write("Python is easy\n")
file.close()

# 6. Write Multiple Lines
with open("students.txt", "w") as file:
    file.writelines(["Rahul\n", "Amit\n", "Ravi\n"])

# 7. Read Using with
with open("students.txt", "r") as file:
    print(file.read())    

# 8. Read Using a Loop
with open("students.txt", "r") as file:
    for line in file:
        print(line.strip())   


# 9. File Handling with Exception Handling
try:
    with open("sample.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")         


# 10. Count Lines, Words and Characters
with open("sample.txt", "r") as file:
    content = file.read()  

print("Lines:", len(content.splitlines()))
print("Words:", len(content.split()))
print("Characters:", len(content)) 


# 11. Copy File Content
with open("sample.txt", "r") as source:
    content = source.read()

with open("copy.txt", "w") as destination:
    destination.write(content)