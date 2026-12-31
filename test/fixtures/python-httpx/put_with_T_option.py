import httpx

headers = {
    'Content-Type': 'application/json',
}

with open('my_file.txt', 'rb') as f:
    content = f.read()

response = httpx.put('http://localhost:28139/twitter/_mapping/user?pretty', headers=headers, content=content)
