def find(s,k):
    for i in range(len(s)):
        if s[i] == k:
            return i+1
    return -1

if __name__ == "__main__":
    s, k = input("Enter string::"),input("Enter the character that need to be searched::")
    print(find(s,k))