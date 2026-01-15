from stats import get_num_words
from stats import sort_list
from stats import get_book_text
import sys

def main():

    if len(sys.argv) != 2:
        raise Exception("Usage: python3 main.py <path_to_book>")
    
    if len(sys.argv) == 2:
        path = sys.argv[1]
        text = get_book_text(path)
        num_words = get_num_words(text)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {path}...")
        print("----------- Word Count ----------")
        print(f"Found {num_words} total words")
        print("--------- Character Count -------")
        sorted_chars = sort_list(text)
        
        for item in sorted_chars:
            char = item["char"]
            num = item["num"]
            if char.isalpha():
                print(f"{char}: {num}")

        print("============= END ===============")
    

main()

