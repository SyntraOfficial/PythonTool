from file_manager import list_files, read_file, delete_file
from text_utils import word_count, reverse_text, to_upper
from api_fetcher import fetch_json

def main():
    while True:
        print("\nPythonTools Menu:")
        print("1. List files")
        print("2. Read file")
        print("3. Delete file")
        print("4. Text utilities")
        print("5. Fetch JSON from API")
        print("0. Exit")
        choice = input("Choose an option: ")
        
        if choice == "1":
            print(list_files())
        elif choice == "2":
            f = input("Enter filename: ")
            print(read_file(f))
        elif choice == "3":
            f = input("Enter filename to delete: ")
            print(delete_file(f))
        elif choice == "4":
            txt = input("Enter text: ")
            print(f"Word count: {word_count(txt)}")
            print(f"Reversed: {reverse_text(txt)}")
            print(f"Uppercase: {to_upper(txt)}")
        elif choice == "5":
            url = input("Enter API URL: ")
            print(fetch_json(url))
        elif choice == "0":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
