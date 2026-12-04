def char_removal(s,p):
    a = ""
    for i in range(len(s)):
        if i == p:
            continue
        a += s[i]
    return a


if __name__ == "__main__":
    s,p = input("Enter The String::"),int(input("Enter the position of character you want to remove::"))
    print(char_removal(s,p))