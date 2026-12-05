def concat(**args):
    final = ""
    for x in s1:
        final += x

    final += " "
    for j in s2:
        final += j

    return final

if __name__ == "__main__":
    s1,s2 = input("Enter 2 strings::").split()
    print(concat())