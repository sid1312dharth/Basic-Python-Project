import os

def create_file(filename):
    try:
        with open(filename, 'x') as f:
            print(f"Fill Name{filename} created successfully.")
    except FileExistsError:
        print(f"File {filename} already exists.")
    except Exception as e:
        print(f"An error occurred: {e}")


def view_file(files):
    files = os.listdir()
    if not files:
        print("No files found in the current directory.")
    else:
        print("Files in the current directory:")
        for file in files:
            print(file)


def delete_file(filename):
    try:
        os.remove(filename)
        print(f"File {filename} deleted successfully.")
    except FileNotFoundError:
        print(f"File {filename} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def read_file(filename):
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print(f"File {filename} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def edit_file(filename):
    try:
        with open(filename, 'a') as file:
            content = input("Enter the content to add to the file: ")
            file.write(content + '\n')
            print(f"File {filename} edited successfully.")
    except FileNotFoundError:
        print(f"File {filename} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    while True:
        print("\nFile Manager")
        print("1. Create File")
        print("2. View File")
        print("3. Read File")
        print("4. Edit File")
        print("5. Delete File")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            filename = input("Enter the filename to create: ")
            create_file(filename)
        elif choice == '2':
            filename = input("Enter the filename to view: ")
            view_file(filename)
        elif choice == '3':
            filename = input("Enter the filename to read: ")
            read_file(filename)
        elif choice == '4':
            filename = input("Enter the filename to edit: ")
            edit_file(filename)
        elif choice == '5':
            filename = input("Enter the filename to delete: ")
            delete_file(filename)
        elif choice == '6':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()