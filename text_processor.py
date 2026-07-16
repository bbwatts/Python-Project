import string

def main_menu():
    while True:
        print("Main Menu:")
        print("1. Count spaces in a string")
        print("2. Exit")

        choice = input("Enter your choice (1 or 2): ")

        if choice == '1':
            count_spaces()
        elif choice == '2':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

def count_spaces():
    text: str = input("Enter a string: ").strip().lower()

    translator: dict = str.maketrans('', '', string.punctuation)
    cleaned_text: str = text.translate(translator)

    space_count = cleaned_text.count(" ")

    words: list = cleaned_text.split()

    total_words: int = len(words)

    print(f"Number of spaces: {space_count}")
    print(f"Number of words: {len(words)}")

    if total_words > 0:
        print(f"Average word length: {sum(len(word) for word in words) / total_words:.2f}")

main_menu()