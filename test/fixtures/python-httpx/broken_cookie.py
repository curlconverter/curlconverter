import httpx

headers = {
    'Cookie': 'a=b; c',
}

response = httpx.get('http://localhost:8888/', headers=headers)
