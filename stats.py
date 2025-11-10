# read the book and return it as a string
def get_book_text(book):
    with open(book) as f:
        return f.read()

# count the number of words in the book
def word_count(book):
    b = get_book_text(book).split()
    length = len(b)
    return length

# count the number of times each character appears
def string_count(imp_book):
    book = get_book_text(imp_book).lower()
    char_dict = {}
    char = 0
    for b in book:
        if b in char_dict:
            char_dict[b] = char_dict[b] + 1
        else:
            char_dict[b] = 1
    return char_dict
