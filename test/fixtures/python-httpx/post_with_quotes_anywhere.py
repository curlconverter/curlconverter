import httpx

cookies = {
    'x': "1'",
    'y': '2"',
}

headers = {
    'A': "''a'",
    'B': '"',
    # 'Cookie': 'x=1\'; y=2"',
    'Content-Type': 'application/x-www-form-urlencoded',
}

content = 'a=b&c="&d=\''

response = httpx.post('http://localhost:28139', cookies=cookies, headers=headers, content=content, auth=("ol'", 'asd"'))
