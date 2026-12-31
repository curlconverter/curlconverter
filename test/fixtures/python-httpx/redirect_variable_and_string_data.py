import os
import httpx

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

content = 'foo'
with open('start' + os.getenv('FILENAME', '') + '$end') as f:
    content += '&' + f.read().replace('\n', '').replace('\r', '')

response = httpx.post('http://localhost:28139', headers=headers, content=content.encode())
