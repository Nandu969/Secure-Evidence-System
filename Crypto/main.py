from evidence import *

print("1. Upload File")
print("2. Verify File")

choice = input("Enter choice: ")

if choice == "1":
    store_file("test.txt")
    print("File uploaded and secured")

elif choice == "2":
    verify_file("test.txt")