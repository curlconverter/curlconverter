import httpx

with httpx.Client(http2=True) as client:
    response = client.get('http://localhost:28139')
