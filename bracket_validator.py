def bracket_validator(word:str)->bool:
    stack=[]
    pairs={
        ')':'(',
        '}':'{',
        ']':'['
    }
    for c in word:
        if c not in "{}[]()":
            continue
        if c in "({[":
            stack.append(c)
        else:
            if not stack or stack[-1]!=pairs[c]:
                return False
            stack.pop()
    return len(stack)==0

# Valid cases
print(bracket_validator("()"))           # True
print(bracket_validator("()[]{}"))       # True
print(bracket_validator("{[()]}"))       # True
print(bracket_validator(""))             # True  (empty string is valid)
print(bracket_validator("hello(hhhh)world{ho}w are"))  #True

# Invalid cases
print(bracket_validator("(]"))           # False
bracket_validator("([)]")         # False
bracket_validator("(((")          # False
bracket_validator("())")          # False
bracket_validator("{[(])}")       # False