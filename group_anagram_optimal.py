def ganagram(**args):
    hashmap = {}
    def ganaram(s):
        
        char = ""
        ls = [0]*26
        for each in s:
            ls[ord(each)-ord('a')] += 1
        frequency_string = []
        char = 'a'
        for keys in ls:
            frequency_string.append(char)
            frequency_string.append(str(keys))
            char = chr(ord(char)+1)
        return ''.join(frequency_string)
    



    
    for s in strs:
        frequency_str = ganaram(s)
        if frequency_str not in hashmap:
            hashmap[frequency_str] = []
        hashmap[frequency_str].append(s)
    return list(hashmap.values())

if __name__ == "__main__":
    strs = ["eat","tea","tan","ate","nat","bat"]
    print(ganagram())