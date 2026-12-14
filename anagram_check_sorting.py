def anagram_check(**args):
    sorted_a = sorted(a)
    sorted_b = sorted(b)
    for i in range(len(a)):
        for j in range(i,len(b)):
            if sorted_a[i] == sorted_b[j]:
                break
            else:
                return False
    return True 

if __name__ == "__main__":
    a = "anagram"
    b = "nagaram"
    print(anagram_check())