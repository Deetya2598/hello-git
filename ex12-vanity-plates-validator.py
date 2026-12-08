def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s) not in range(2,7):
        return False
    if not s[:2].isalpha() or not s[:2].isupper():
        return False
    if not s.isalnum():
        return False
    seen_digit = False
    for ch in s[2:]:
        if ch.isdigit():
            if not seen_digit and ch == "0":
                return False
            seen_digit = True
        elif seen_digit:
            return False
    return True

main()
