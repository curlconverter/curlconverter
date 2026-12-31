import httpx

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

content = '{"title":"china1"}'

response = httpx.post('http://localhost:28139/post', headers=headers, content=content)
