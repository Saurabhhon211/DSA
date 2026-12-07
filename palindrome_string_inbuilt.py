def palindrome(s):
    return s == s[::-1]


if __name__ == "__main__":
    s = input("Enter the string::")
    if palindrome(s):
        print("Palindrome")
    else:
        print("Not Palindrome")