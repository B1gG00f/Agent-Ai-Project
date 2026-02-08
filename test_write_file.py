from functions.write_files import write_file

print("Result for test calculator, lorem.txt:")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

print("Result for test calculator, pkg/morelorem.txt:")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

print("Result for test calculator, lorem.txt:")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
