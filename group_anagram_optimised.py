def group_anagram(**args):
    hashmap = {}
    for string in s:
        bucket = [0] * 26
        for element in string:
            bucket[ord(element)-ord('a')] += 1

        frequency = []
        char = 'a'
        for freq in bucket:
            frequency.append(char)
            frequency.append(str(freq))
            char = chr(ord(char)+1)

        frequency = ''.join(frequency)

        if frequency not in hashmap:
            hashmap[frequency] = []
        hashmap[frequency].append(string)
    return list(hashmap.values())


if __name__ == "__main__":
    s = ["eat","tea","tan","ate","not","bat"]

    print(group_anagram())

    
