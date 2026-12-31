import httpx

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

content = '{"admins":{"names":[], "roles":[]}, "readers":{"names":["joe"],"roles":[]}}'

response = httpx.put('http://localhost:28139/test/_security', headers=headers, content=content, auth=('admin', '123'))
