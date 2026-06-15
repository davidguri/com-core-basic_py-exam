def sculptor(text: str) -> str:
    i = 0
    result = ""
    lower = True
    while i < len(text):
        if text[i].isalpha():
            if lower:
                result += text[i].lower()
            else:
                result += text[i].upper()
            lower = not lower
        else:
            result += text[i]
        i += 1
    return result


print(sculptor("Hello world"))
print(sculptor("a-bC-dEf-ghIj"))
print(sculptor("ab"))
