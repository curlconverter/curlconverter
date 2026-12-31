import sys
import httpx

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

content = sys.stdin.read().replace('\n', '').replace('\r', '').encode()

response = httpx.post('http://localhost:28139', headers=headers, content=content)
