from stats import word_count, string_count, sort_on, sort_num

# main() to test what I am doing
def main():
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    wc = word_count("books/frankenstein.txt")
    print("----------- Word Count ----------")
    print(f"Found {wc} total words")
    sc = string_count("books/frankenstein.txt")
    sort = sort_num(sc)
    print("--------- Character Count -------")
    # python
    for item in sort:
        ch = item["char"]
        if not ch.isalpha():
            continue
        print(f"{ch}: {item['num']}")
    


main()