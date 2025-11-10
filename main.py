from stats import word_count, string_count, sort_on, sort_num

# main() to test what I am doing
def main():
    import sys
    try:
        book_to_analyze = sys.argv[1]
        print(book_to_analyze)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {book_to_analyze}...")
        wc = word_count(book_to_analyze)
        print("----------- Word Count ----------")
        print(f"Found {wc} total words")
        sc = string_count(book_to_analyze)
        sort = sort_num(sc)
        print("--------- Character Count -------")
        # python
        for item in sort:
            ch = item["char"]
            if not ch.isalpha():
                continue
            print(f"{ch}: {item['num']}")
        
    except Exception:
        print("Usage: python3 main.py <path_to_book>", file=sys.stderr)
        sys.exit(1)
    


main()