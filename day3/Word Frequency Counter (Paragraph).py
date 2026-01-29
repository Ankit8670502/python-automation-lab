def word_freq_counter(str):
    freq = {}
    str=str.lower()
    str=str.replace(",",'')
    str=str.replace(".",'')
    str=str.replace("/",'')
    str=str.replace("?",'')

    words=str.split()
    for word in words:
        if word not in freq:
            freq[word]=1
        else:
            freq[word]=freq[word]+1
    return freq
str="AI agents are powerful. AI agents automate tasks."
print(word_freq_counter(str))