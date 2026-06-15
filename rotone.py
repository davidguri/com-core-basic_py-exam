def rotate_one(word: str, index: int) -> str:
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    result = ""
    for c in word:
        if c.lower() in alphabet:
            new_index = (alphabet.index(c) + index) % 26
            result += alphabet[new_index]
        else:
            result += c

    return result


print(rotate_one("az", 5))
print(rotate_one("az", 2))
print(rotate_one("az", 67))
print(rotate_one("az", 90))
print(rotate_one("az", 2))
print(rotate_one("az", 1))
print(rotate_one("az", 7))
