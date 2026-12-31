import httpx

proxy = 'socks4://1.1.1.1:8888'

response = httpx.get('http://localhost:28139', proxy=proxy)
