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

# helper funtion to tell which key to sort
def sort_on(char_dict):
    return char_dict["num"]

# sort the char dict by number of instances
def sort_num(char):
    items = []
    for c, n in char.items():
        items.append({"char": c, "num": n})
    items.sort(key=sort_on, reverse=True)
    return items




