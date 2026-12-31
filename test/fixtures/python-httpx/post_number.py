import httpx

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

content = '123'

response = httpx.post('http://localhost:28139', headers=headers, content=content)
