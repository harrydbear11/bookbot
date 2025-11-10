from stats import word_count, string_count

# main() to test what I am doing
def main():
    wc = word_count("books/frankenstein.txt")
    print(f"Found {wc} total words")
    sc = string_count("books/frankenstein.txt")
    print(sc)

    
main()