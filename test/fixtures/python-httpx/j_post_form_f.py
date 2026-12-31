import httpx

files = {
    'd1': (None, 'data1'),
    'd2': (None, 'data'),
}

response = httpx.post('http://localhost:28139/post', files=files)
