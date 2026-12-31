import httpx

response = httpx.get('http://localhost:28139/', auth=httpx.DigestAuth('some_username', 'some_password'))
