def camelcase(**args):
    a = ""
    for i in range(len(s)):
        if i == 0:
            a += s[i]
        elif s[i] == " ":
            a += s[i+1].upper()
        elif s[i-1] == " ":
            continue
        else:
            a += s[i]

    return a


if __name__ == "__main__":
    s = input("Enter the string::")
    print(camelcase())