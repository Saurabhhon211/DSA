from string import ascii_lowercase

def panagram(**args):
    for ch in ascii_lowercase:
        found = False
        for i in range(len(s)):
            if ch == s[i].lower():
                found = True
                break
        if found == False:
            return False
    return True


if __name__ == "__main__":
    s = input("Enter The Sentence::")
    if panagram():
        print("Panagram!!!")
    else:
        print("Not Panagram!!!")