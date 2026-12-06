def substring(**args):
    count = 0
    for i in range(len(s)):
        if s[i] == '1':
            for j in range(i+1,len(s)):
                if s[j] == '1':
                    count += 1
    return count

if __name__ == "__main__":
    s = input("Enter the Binary String::")
    print(substring())

    