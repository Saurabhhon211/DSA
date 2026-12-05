def reverse_string(**args):
    a = ""
    for i in range(len(s)-1,-1,-1):
        a += s[i]
    return a

if __name__ == "__main__":
    s = input("Enter the string::")
    print(reverse_string())