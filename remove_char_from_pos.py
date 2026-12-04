def char_removal(s,p):
    return s[:p] + s[p+1:] 

if __name__ == "__main__":
    s,p = input("Enter The String::"),int(input("Enter the position of character you want to remove::"))
    print(char_removal(s,p))