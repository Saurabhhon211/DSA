def remove_occurance(**args):
    return s.replace(c,"")

if __name__ == "__main__":
    s,c = input("Enter the string::"),input("Enter the character you want to remove::")
    print(remove_occurance())