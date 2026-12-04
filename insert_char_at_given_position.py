def char_pos(s,p,c):
    a = ""
    for i in range(len(s)):
        if i+1 == p:
            a += c
        a += s[i]
    return a
        


if __name__ == "__main__":
    s,p,c = input("Enter string::"),int(input("Enter position::")),input("Enter char::")
    print(char_pos(s,p,c))