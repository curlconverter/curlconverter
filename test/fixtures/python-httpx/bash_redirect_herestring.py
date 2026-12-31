import sys
import httpx

headers = {
    "'Accept'": "'application/json'",
    'Authorization': 'Bearer 000000000000000-0000',
    'Content-Type': 'application/json',
}

content = sys.stdin.buffer.read()

response = httpx.post('http://localhost:28139/api/servers/00000000000/shared_servers/', headers=headers, content=content)
