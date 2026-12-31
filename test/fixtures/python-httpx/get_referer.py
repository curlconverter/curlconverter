import httpx

headers = {
    'X-Requested-With': 'XMLHttpRequest',
    'User-Agent': 'SimCity',
    'Referer': 'https://website.com',
}

response = httpx.get('http://localhost:28139', headers=headers)
