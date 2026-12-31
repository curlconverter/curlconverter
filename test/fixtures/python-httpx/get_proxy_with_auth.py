import httpx

proxy = 'http://anonymous:anonymous@localhost:8080'

response = httpx.get('http://localhost:28139', proxy=proxy)
