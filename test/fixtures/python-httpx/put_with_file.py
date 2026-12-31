import httpx

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

with open('new_file') as f:
    content = f.read().replace('\n', '').replace('\r', '').encode()

response = httpx.put('http://localhost:28139/upload', headers=headers, content=content)
