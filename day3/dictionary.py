def frequency(str):
    freq = {}
    for i in range(0,len(str)):
        if str[i]==' ':
            continue
        if str[i] in freq:
            freq[str[i]]=freq[str[i]]+1
        else:
            freq[str[i]]=1
    return freq
str='hello world'
print(frequency(str))