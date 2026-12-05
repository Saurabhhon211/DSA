def remove_occurance(s,c):
    a = ""
    for i in range(len(s)):
        if s[i] == c:
            continue
        a += s[i]
    return a


if __name__ == "__main__":
    s,c = input("Enter the string::"),input("Enter the character you want to reomve::")
    print(remove_occurance(s,c))