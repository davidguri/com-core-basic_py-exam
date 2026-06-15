def reverseMatrix(s: list[list[int]]) -> list[list[int]]:
    for row in s:
        row.reverse()
    return s


i = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(reverseMatrix(i))
