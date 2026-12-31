import httpx

headers = {
    'Authorization': 'Bearer ACCESS_TOKEN',
    'X-Nice': 'Header',
}

files = {
    'attributes': (None, '{"name":"tigers.jpeg", "parent":{"id":"11446498"}}'),
    'file': open('myfile.jpg', 'rb'),
}

response = httpx.post('http://localhost:28139/api/2.0/files/content', headers=headers, files=files)
