def frequency(str):
    freq = {}
    for ch in str:
        if ch==' ':
            continue
        if ch not in freq:
            freq[ch]=1
        else:
            freq[ch]=freq[ch]+1
    for ch in str:
        if ch==' ':
            continue
        if freq[ch]==1:
            return ch

str=' swiss hello'
print(frequency(str))
