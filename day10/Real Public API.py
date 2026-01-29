import requests

url = "https://jsonplaceholder.typicode.com/posts"

response=requests.get(url)

print(response.status_code)

data=response.json()

count=0
print(data[0])
for col in data:
    if col["userId"]==1 and len(col.get("title"))>40:
        count+=1

print(count)
for col in data:
    print(col.get("title"))