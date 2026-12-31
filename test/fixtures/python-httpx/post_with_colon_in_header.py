import httpx

headers = {
    'Content-Type': 'application/json',
    'key': 'abcdefg',
}

response = httpx.post('http://localhost:28139/endpoint', headers=headers)
