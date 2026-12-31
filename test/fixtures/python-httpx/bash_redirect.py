import httpx

headers = {
    'X-Requested-With': 'curl',
    'Content-Type': 'text/xml',
}

params = {
    'action': 'create',
    'title': 'UnixRecord',
    'username': 'root',
    'password': 'abc123',
    'ips': '10.10.10.10',
}

with open('add_params.xml', 'rb') as f:
    content = f.read()

response = httpx.post(
    'http://localhost:28139/api/2.0/fo/auth/unix/',
    params=params,
    headers=headers,
    content=content,
    auth=('USER', 'PASS'),
)
