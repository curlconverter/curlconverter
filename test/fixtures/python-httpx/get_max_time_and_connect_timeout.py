import httpx

response = httpx.get('http://localhost:28139', timeout=httpx.Timeout(6.72, connect=13.9999))
