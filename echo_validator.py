def isPalindrome(s: str) -> bool:
    result=""
    for x in s:
        if x.isalnum():
            result+=x.lower()
    return result==result[::-1]

print(isPalindrome("racecar"))
print(isPalindrome("A man nama"))
print(isPalindrome("Able was I ere I saw Elba"))
print(isPalindrome("A man, a plan, a canal: Panama"))

print(isPalindrome("A man, a plan, a canal: Panama"))  # True
print(isPalindrome("hello"))                           # False
print(isPalindrome("No 'x' in Nixon"))                 # True
print(isPalindrome("12321"))                           # True