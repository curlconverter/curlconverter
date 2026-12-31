import httpx

headers = {
    'sec-ch-ua': '" Not A;Brand";v="99", "Chromium";v="92"',
}

response = httpx.get('http://localhost:28139', headers=headers)
