def reverse(**args):
    l1 = []
    stack = []
    #l1.extend([string for string in s])
    #stack.extend([l1.pop() for i in range(len(s))])
    #below 2 for loops can we written as above commented 2 lines
    for string in s:
        l1.append(string)

    for ch in range(len(l1)):
        stack.append(l1.pop())

    return ''.join(stack)

if __name__ == "__main__":
    s = input("Enter the string::")
    print(reverse())