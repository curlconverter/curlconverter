import httpx

with open('file.txt', 'rb') as f:
    content = f.read()

response = httpx.put('http://localhost:28139/file.txt', content=content)
