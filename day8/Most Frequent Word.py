file=open("../sample.txt","r")
content = file.read().lower()
print(content)
words=content.split()
w={}
for word in words:
    word=word.strip(".,?/!")
    if word in w:
        w[word]=w[word]+1
    else:
        w[word]=1
print(w)
max_count=0
max_word=''
stop_words = ["is", "the", "a", "and", "in"]
for word in w:
    if word in stop_words:
        continue
    if w[word]>max_count:
        max_count=w[word]
        max_word=word
print(f"max_word is :{max_word}, max_count is : {max_count}")