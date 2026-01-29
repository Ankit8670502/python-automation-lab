file = open("server.log","r")
content = file.readlines()
print(f"total logs : {len(content)}")
count_info=0
conut_error=0
count_warning=0
for line in content:
    line=line.lower()
    if 'error' in line:
        conut_error+=1
    if 'warning' in  line:
        count_warning+=1
    if 'info' in line:
        count_info+=1
if len(content)>0:
    error_percent=(conut_error/len(content))*100
else:
    print("No logs")
if error_percent>30:
    print("System Unstable")
print(f'''info = {count_info}
warning = {count_warning}
error = {conut_error}''')