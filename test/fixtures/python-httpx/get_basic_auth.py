import httpx

response = httpx.get('http://localhost:28139/', auth=('some_username', 'some_password'))
