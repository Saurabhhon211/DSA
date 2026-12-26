
def anagram(**args):
    a1 = a.lower()
    a2 = b.lower()

    a1 = a1.replace(" ", "")
    a2 = a2.replace(" ", "")

    if len(a1) != len(a2):
        return False

    counts = [0] * 26

    for ch in a1:
        counts[ord(ch) - ord('a')] += 1

    for ch2 in a2:
        counts[ord(ch2) - ord('a')] -= 1

    for count in counts:
        if count != 0:
            return False

    return True


if __name__ == "__main__":
    a = "testing"
    b = "setting"
    print(anagram())
