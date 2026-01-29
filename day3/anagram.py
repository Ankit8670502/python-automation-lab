str1=input("Enter string 1")
str2=input("Enter string 2")
def cnt(str):
    freq = {}
    for ch in str:
        if ch not in freq:
            freq[ch]=1
        else:
            freq[ch]=freq[ch]+1
    return freq
def anagram(str1,str2):
    str1=str1.replace(' ','').lower()
    str2=str2.replace(' ','').lower()
    if cnt(str1)==cnt(str2):
        return True
    else:
        return False
print(cnt(str1))
print(cnt(str2))

print(anagram(str1,str2))