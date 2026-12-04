def remove(s,p):
    return s[:p] + s[p+1:]


if __name__ == "__main__":
    s,p = input("Enter the string::"),int(input("Enter the position of character you want to remove::"))
    print(remove(s,p))
