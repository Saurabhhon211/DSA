def reverse_string(s):
    left = 0
    right = len(s)-1
    s = list(s)
    while left < right:
        s[left],s[right] = s[right],s[left]
        left += 1
        right -= 1

    return ''.join(s)

if __name__ == "__main__":
    s = input("Enter the string::")
    print(reverse_string(s))