import httpx

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

content = "foo=\\'bar\\'"

response = httpx.post('http://localhost:28139/', headers=headers, content=content)
