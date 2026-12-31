import httpx

data = {
    'field': "don't you like quotes",
}

response = httpx.post('http://localhost:28139', data=data)
