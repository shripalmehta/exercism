from collections import Counter
def is_isogram(string):
    string = string.lower().replace(' ', '-')
    words = string.split('-')
    sentence = ''.join(words)
    return len(sentence)==len(set(sentence))