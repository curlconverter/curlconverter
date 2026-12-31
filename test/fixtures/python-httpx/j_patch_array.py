import httpx

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

content = 'item[]=1&item[]=2&item[]=3'

response = httpx.patch('http://localhost:28139/patch', headers=headers, content=content)
