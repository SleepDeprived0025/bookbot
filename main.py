import sys
from stats import get_word_count, get_letter_count, sort_word_dict


def get_book_text(book_path):
    with open(book_path) as f:
        book_content = f.read()
    print(book_content)

def print_report(character_count, word_count, book):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for item in character_count:
        print(f"{item["char"]}: {item["num"]}")

def main():
    if(len(sys.argv) < 2):
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        letter_count_dict = get_letter_count(sys.argv[1])
        print_report(sort_word_dict(letter_count_dict), get_word_count(sys.argv[1]), sys.argv[1])

main()