def is_subsequence(**args):
    itr1,itr2 = 0,0
    while itr1 < len(s) and itr2 < len(t):
        if s[itr1] == t[itr2]:
            itr1 += 1
            itr2 += 2
        else:
            itr2 += 1

    return len(s) == itr1



if __name__ == "__main__":
    s = "abc"
    t = "ahbgdc"
    if is_subsequence:
        print("Subsequence")
    else:
        print("Not a Subsequence")