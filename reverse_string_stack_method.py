def reverse(**args):
    string = []
    stack = [None] * len(s) #Values are required in list of stack so that we can use as below i.e stack[i] 
    for c in s:
        string.append(c)

    for i in range(len(string)):
        stack[i] = string.pop()

    return ''.join(stack)


if __name__ == "__main__":
    s = input("Enter the string::")
    print(reverse())