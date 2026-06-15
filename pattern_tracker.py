def Pattern_tracker(num: str) -> int:
    count = 0
    i = 0
    while i < len(num) - 1:
        if num[i].isdigit() and num[i + 1].isdigit():
            if int(num[i]) == int(num[i + 1]) - 1:
                count += 1
        i += 1
    return count


print(Pattern_tracker("123a456"))
