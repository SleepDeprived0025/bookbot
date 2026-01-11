def get_word_count(book_path):
    word_count = 0
    with open(book_path) as f:
        book_content = f.read()
        book_separated = book_content.split()
        for word in book_separated:        
            word_count += 1
    return word_count

def get_letter_count(book_path):
    word_dict = dict()
    with open(book_path) as f:
        book_content = f.read().lower()
        for letter in book_content:
            if letter in word_dict:
                word_dict[letter] += 1
            else:
                word_dict[letter] = 1
    return word_dict

def sort_word_dict(dict):
    sorted_dicts_list = []
    for dict_char in dict:
        list_item = {"char" : dict_char, "num" : dict[dict_char]}
        sorted_dicts_list.append(list_item)
    for item in sorted_dicts_list:
        if(item["char"].isalpha()):
            continue
        else:
            sorted_dicts_list.remove(item)
    def numFunc(e):
        return e["num"]
    sorted_dicts_list.sort(key = numFunc, reverse=True)
    return sorted_dicts_list