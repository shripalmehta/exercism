def response(hey_bob):
    if hey_bob.strip() == "":
        return "Fine. Be that way!"
    elif hey_bob[-1] == '?' and hey_bob == hey_bob.upper() and any(i.isalpha() for i in list(hey_bob)):
        return "Calm down, I know what I'm doing!"
    elif hey_bob.strip()[-1] == '?':
        return "Sure."
    elif hey_bob == hey_bob.upper() and any(i.isalpha() for i in list(hey_bob)):
        return "Whoa, chill out!"
    else:
        return "Whatever."