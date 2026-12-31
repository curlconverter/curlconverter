import httpx

data = {
    'grant_type': 'client_credentials',
}

response = httpx.post('http://localhost:28139/api/oauth/token/', data=data, auth=('foo', 'bar'))
