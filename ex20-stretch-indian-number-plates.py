
def is_valid_in(s):
    is_valid = True
    if len(s)!=9 and len(s)!=10:
        is_valid = False
    elif len(s) ==9:
        if not s[:2].isalpha() and not s[:2].isupper():
            is_valid = False
        elif not s[2:4].isdigit():
            is_valid = False
        elif not s[4].isalpha() and not s[4].isupper():
            is_valid = False
        elif not s[5:].isdigit():
            is_valid = False
        else:
            is_valid = True
    elif len(s) ==10:
        if not s[:2].isalpha() and not s[:2].isupper():
            is_valid = False
        elif not s[2:4].isdigit():
            is_valid = False
        elif not s[4:6].isalpha() and not s[4:6].isupper():
            is_valid = False
        elif not s[6:].isdigit():
            is_valid = False
        else:
            is_valid = True     
    return is_valid
