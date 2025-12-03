#function to check Anagram strings
def checkAnagrams(s1, s2):
    d_s1 = frequency(s1)
    d_s2 = frequency(s2)
    #checking the count of each letter
    if d_s1 == d_s2:
        return True
    else:
        return False
    
#driver code
inp1 = input("Enter string 1: ")
inp2 = input("Enter string 2: ")
print(checkAnagrams(inp1,inp2))