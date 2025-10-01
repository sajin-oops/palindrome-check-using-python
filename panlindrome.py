def is_palindrome(text):
    text = str(text)
    return text == text[::-1]

name = "sajin"
word = "141"
print(is_palindrome(name))
print(is_palindrome(word))

'''
O/P

False
True

'''