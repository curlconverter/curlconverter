import httpx

files = {
    'name': (None, 'value'),
}

response = httpx.post('http://localhost:28139/upload', files=files)
