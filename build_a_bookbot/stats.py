def get_word_count(text: str) -> int:
    return len(text.split())

def get_char_counts(text: str) -> dict[str, int]:
    char_counts: dict[str, int] = {}

    for i in range(len(text)):
        char = text[i].lower()
        if(char not in char_counts):
            char_counts[char] = 1
            continue

        char_counts[char] += 1


    return char_counts
