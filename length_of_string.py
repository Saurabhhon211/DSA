def string_length(s):
    count = 0
    for string in s:
        count += 1
    return count



if __name__ == "__main__":
    s = input()
    print(string_length(s))