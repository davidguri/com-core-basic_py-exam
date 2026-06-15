def builder(text: str) -> str:
    result = ""
    for x in text:
        if x.isupper():
            result += x.lower()
        elif x.islower():
            result += x.upper()
        else:
            result += x
    return result


print(builder("UDUIDfuh6jhg8? L"))
