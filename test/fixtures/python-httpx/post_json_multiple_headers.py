import httpx

headers = {
    'Content-Type': 'application/json',
    'X-API-Version': '200',
}

json_data = {
    'userName': 'username123',
    'password': 'password123',
    'authLoginDomain': 'local',
}

response = httpx.post('http://localhost:28139/rest/login-sessions', headers=headers, json=json_data, verify=False)

# Note: json_data will not be serialized by httpx
# exactly as it was in the original request.
#content = '{"userName":"username123","password":"password123", "authLoginDomain":"local"}'
#response = httpx.post('http://localhost:28139/rest/login-sessions', headers=headers, content=content, verify=False)
