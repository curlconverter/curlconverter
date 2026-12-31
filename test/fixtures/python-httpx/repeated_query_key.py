import httpx

params = {
    'key': [
        'one',
        'two',
    ],
}

response = httpx.get('http://localhost:28139', params=params)
