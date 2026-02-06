from functions.get_file_content import get_file_content

print("Result for test file lorem.txt:")
print(get_file_content("calculator", "lorem.txt"))

print("Result for test file main.py:")
print(get_file_content("calculator", "main.py"))

print("Result for test file pkg/calculator.py:")
print(get_file_content("calculator", "pkg/calculator.py"))

print("Result for test file /bin/cat:")
print(get_file_content("calculator", "/bin/cat"))

print("Result for test file pkg/does_not_exist.py:")
print(get_file_content("calculator", "pkg/does_not_exist.py"))