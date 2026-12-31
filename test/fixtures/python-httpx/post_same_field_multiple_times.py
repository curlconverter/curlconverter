import httpx

data = {
    'foo': [
        'bar',
        '',
        'barbar',
    ],
}

response = httpx.post('http://localhost:28139/', data=data)
