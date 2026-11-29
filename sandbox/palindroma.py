def is_palindrome(s):
    s = s.lower()
    filtered = ''.join(char for char in s if char.isalpha())
    return filtered == filtered[::-1]

if __name__ == "__main__":
    user_input = input("Enter a string: ")
    reversed_str = user_input[::-1]
    print("Reversed string:", reversed_str)
    print("Is palindrome?", is_palindrome(user_input))
