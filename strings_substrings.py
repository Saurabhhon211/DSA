def substring(**args):
    r = []
    for i in range(len(s)):
        for j in range(i,len(s)):
            r.append(s[i:j+1])
    
    return r

if __name__ == "__main__":
    s =input("Enter the string::")
    res = substring()
    for i in res:
        print(i,end="\n")