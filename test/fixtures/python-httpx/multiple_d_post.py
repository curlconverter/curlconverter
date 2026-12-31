import httpx

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

content = 'version=1.2&auth_user=fdgxf&auth_pwd=oxfdscds&json_data={ "operation": "core/get", "class": "Software", "key": "key" }'

response = httpx.post('http://localhost:28139/webservices/rest.php', headers=headers, content=content)
