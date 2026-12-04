def translate(text):
    """Translates English text to Pig Latin.

    Args:
        text: The English text to translate.

    Returns:
        The translated Pig Latin text.
    """

    words = text.split()
    pig_latin_words = []

    for word in words:
        if word.startswith(('a', 'e', 'i', 'o', 'u', 'xr', 'yt')):
            pig_latin_word = word + 'ay'
        elif word.startswith('qu'):
            pig_latin_word = word[2:] + word[:2] + 'ay'
        elif word[0] == 'y':
            pig_latin_word = word[1:] + word[0] + 'ay'
        elif word[1:3] == 'qu':
            pig_latin_word = word[3:] + word[:3] + 'ay'
        else:
            # Handle words starting with consonants, including 'qu' cases
            consonant_cluster = ""
            for i, char in enumerate(word):
                if char not in 'aeiouy':
                    consonant_cluster += char
                else:
                    break
            pig_latin_word = word[len(consonant_cluster):] + consonant_cluster + 'ay'

        pig_latin_words.append(pig_latin_word)

    return ' '.join(pig_latin_words)