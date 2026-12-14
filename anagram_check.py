def anagram_check(**args):
    if len(a) != len(b):
        return False
    
    for i in range(len(a)):
        found = False
        for j in range(len(b)):
            if a[i] == b[j]:
                found = True
                break
        if not found:
            return False
    return True      


if __name__ == "__main__":
    a = "anagram"
    b = "nagaram"
    print(anagram_check())