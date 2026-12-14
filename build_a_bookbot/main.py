import stats as s

def main():
    book_text = get_book_text("./books/frankenstein.txt")
    word_count =  s.get_word_count(book_text)
    char_counts = s.get_char_counts(book_text)
    sorted_char_sets = s.chars_dict_to_sorted_list(char_counts)

    print(f"Found {word_count} total words")
    print(sorted_char_sets)


def get_book_text(file_path: str) -> str:
    with open(file_path) as f:
        return f.read()

main()
