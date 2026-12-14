import sys

import stats as s


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    word_count = s.get_word_count(book_text)
    char_counts = s.get_char_counts(book_text)
    sorted_char_sets = s.chars_dict_to_sorted_list(char_counts)

    print_report(book_path, word_count, sorted_char_sets)


def get_book_text(file_path: str) -> str:
    with open(file_path) as f:
        return f.read()


def print_report(
    book_path: str, word_count: int, sorted_char_sets: list[tuple[str, int]]
):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for char_set in sorted_char_sets:
        if not char_set[0].isalpha():
            continue

        print(f"{char_set[0]}: {char_set[1]}")
    print("============= END ===============")


main()
