def Sort_string(tlist: list) -> list:
    def count_vowels(word):
        count = 0
        for c in word.lower():
            if c in "aeiouy":
                count += 1
        return count

    return sorted(tlist, key=lambda s: (count_vowels(s), len(s), s))


# Basic cases
print(Sort_string(["apple", "bat", "car", "ae", "b"]))
# ['b', 'ae', 'bat', 'car', 'apple']

# Same vowel count, different lengths
print(Sort_string(["dog", "cat", "hi", "a"]))
# ['a', 'hi', 'cat', 'dog']

# Same vowel count and length → lexicographical order
print(Sort_string(["bat", "cat", "ant"]))
# ['ant', 'bat', 'cat']

# Mixed uppercase and lowercase
print(Sort_string(["Apple", "banana", "Kiwi", "grape"]))
# sorted by vowel count (case-insensitive)

# Edge cases
print(Sort_string([]))
# []

print(Sort_string(["a", "e", "i", "o", "u"]))
# ['a', 'e', 'i', 'o', 'u']

print(Sort_string(["bbb", "ccc", "ddd"]))
# ['bbb', 'ccc', 'ddd']  (no vowels, same length → lex order)
