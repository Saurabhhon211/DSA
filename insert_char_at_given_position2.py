def f1(s,p,c):
    return s[:p] + c + s[p:]

if __name__ == "__main__":
    s,p,c = input("Enter String::"),int(input("Enter Position::")),input("Enter Character::")
    print(f1(s,p,c))