import httpx

headers = {
    'Range': 'bytes=600-',
}

response = httpx.get('http://localhost:28139', headers=headers)
