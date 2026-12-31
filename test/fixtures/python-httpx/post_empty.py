import httpx

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

response = httpx.post('http://localhost:28139', headers=headers)
