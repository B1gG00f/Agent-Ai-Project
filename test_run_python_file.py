from functions.run_python_file import run_python_file

def main():

    print("Results for test: main.py:")
    print(run_python_file("calculator", "main.py"))
    
    print("Results for test: main.py and 3 + 5")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    
    print("Results for test: tests.py:")
    print(run_python_file("calculator", "tests.py"))
    
    print("Results for test: ../main.py")
    print(run_python_file("calculator", "../main.py"))
    
    print("Results for test: nonexistent.py")
    print(run_python_file("calculator", "nonexistent.py"))
    
    print("Results for test: lorem.txt")
    print(run_python_file("calculator", "lorem.txt"))

if __name__ == "__main__":
    main()