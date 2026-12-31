import httpx

headers = {
    'foo': 'bar',
}

response = httpx.get('http://localhost:28139/', headers=headers)
