file_name = "student.txt"

# Writing to a file
with open(file_name, "w") as file:
    file.write("Name: Pavana\n")
    file.write("Department: AI & ML\n")
    file.write("Skills: Python, Java, SQL\n")

# Reading from a file
with open(file_name, "r") as file:
    content = file.read()
    print("File Content:")
    print(content)

# Appending data
with open(file_name, "a") as file:
    file.write("Status: Graduate\n")

print("File operations completed successfully!")
