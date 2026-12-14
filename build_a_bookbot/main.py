from stats import get_word_count, get_char_counts

def main():
    book_text = get_book_text("./books/frankenstein.txt")
    word_count =  get_word_count(book_text)
    char_counts = get_char_counts(book_text)

    print(f"Found {word_count} total words")
    print(char_counts)


def get_book_text(file_path: str) -> str:
    with open(file_path) as f:
        return f.read()

main()
