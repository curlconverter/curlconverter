import httpx

response = httpx.get('http://localhost:28139')


response = httpx.get('http://localhost:28139/second')


with open('input_redirected_file.txt', 'rb') as f:
    content = f.read()

response = httpx.put('http://localhost:28139/third', content=content)
