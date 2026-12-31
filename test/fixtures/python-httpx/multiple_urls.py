import httpx

data = {
    'fooo': 'blah',
}

with open('file.txt', 'rb') as f:
    file_contents = f.read()
response = httpx.put('http://localhost:28139/file.txt', content=file_contents)

params = {
    'params': 'perurltoo',
}
with open('myfile.jpg', 'rb') as f:
    file_contents = f.read()
response = httpx.put('http://localhost:28139/myfile.jpg', params=params, content=file_contents)

response = httpx.post('http://localhost:28139', data=data)


data = {
    'different': 'data',
    'time': 'now',
}

response = httpx.post('http://localhost:28139', data=data)
