def is_pangram(sentence):
    # prepare a set of all characters from the English alphabet
    alphabet = set("qwertyuiopasdfghjklzxcvbnm")
    # prepare a set of characters from the sentence
    my_set = set(sentence.lower())

    # loop thru the alphabet set and verify that every character comes in the sentence at least once
    for i in alphabet:
        if i not in my_set:
            return False
    return True

    