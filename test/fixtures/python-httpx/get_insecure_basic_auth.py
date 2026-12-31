import httpx

response = httpx.get('http://localhost:28139/', verify=False, auth=('some_username', 'some_password'))
