import re

UKRAINIAN_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
LATIN_ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def word_sort_key(word):
    clean_word = re.sub(r"[^a-zA-Zа-яА-ЯіІїЇєЄґҐ']", "", word).lower()

    if not clean_word:
        return (2, "")

    first_char = clean_word[0]

    if first_char in UKRAINIAN_ALPHABET:
        return (0, clean_word)
    elif first_char in LATIN_ALPHABET:
        return (1, clean_word)
    else:
        return (2, clean_word)


with open("text_input.txt", "r", encoding="utf-8") as file:
    text = file.read()

print("Початковий текст:\n")
print(text)

words = text.split()
sorted_words = sorted(words, key=word_sort_key)

print("\nВідсортовані слова:\n")
print(sorted_words)