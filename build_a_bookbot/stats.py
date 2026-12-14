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


def sort_on(char_set: tuple[str, int]) -> int:
    return char_set[1]


def chars_dict_to_sorted_list(char_counts: dict[str, int]) -> list[tuple[str, int]]:
    char_sets: list[tuple[str, int]] = []

    for char in char_counts:
        char_sets.append((char, char_counts[char]))

    return sorted(char_sets, reverse=True, key=sort_on)
