from functions.get_files_info import get_files_info

print("Result for current directory:")
result = get_files_info("calculator", ".")
indented = "\n".join("  " + line for line in result.splitlines())
print(indented)

print("Result for 'pkg' directory:")
result = get_files_info("calculator", "pkg")
indented = "\n".join("  " + line for line in result.splitlines())
print(indented)

print("Result for '/bin' directory:")
result = get_files_info("calculator", "/bin")
indented = "\n".join("  " + line for line in result.splitlines())
print(indented)

print("Result for '../' directory:")
result = get_files_info("calculator", "../")
indented = "\n".join("  " + line for line in result.splitlines())
print(indented)