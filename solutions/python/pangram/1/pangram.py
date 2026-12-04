def is_pangram(sentence):
    alphabet = set("qwertyuiopasdfghjklzxcvbnm")
    my_set = set(sentence.lower())
    
    for i in alphabet:
        if (not i in my_set):
            return False
    return True

    