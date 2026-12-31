import httpx

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

content = '{"keywords":"php","page":1,"searchMode":1}'

response = httpx.post('http://localhost:28139/api/xxxxxxxxxxxxxxxx', headers=headers, content=content)
