def check_binary(**args):
    for i in s:
        #if i == '0' or i == '1':
            #return True
        return True if i == '0' or i == '1' else False

if __name__ == "__main__":
    s = input("Enter the string::")
    if check_binary:
        print("Binary")
    else:
        print("Not Binary")