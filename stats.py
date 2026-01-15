def get_num_words(text):
    words = text.split()
    return len(words)

def get_book_text(path):
    with open(path) as f:
        return f.read()

def get_num_characters(text):
    dict = {}
    for char in text.lower():
        if char in dict:
            dict[char] +=1
        else:
            dict[char] =1
    return dict

def sort_on(c):
    return c["num"]
    
def sort_list(text):
    chars_dict = get_num_characters(text)
    
    sorted_list = []
    for char in chars_dict:
        sorted_list.append({"char": char, "num": chars_dict[char]})
        
    sorted_list.sort(reverse = True, key = sort_on )

    return sorted_list

