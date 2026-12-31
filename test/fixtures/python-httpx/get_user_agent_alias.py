import httpx

headers = {
    'x-msisdn': 'XXXXXXXXXXXXX',
    'user-agent': 'Mozilla Android6.1',
}

params = {
    'p': '5',
    'pub': 'testmovie',
    'tkn': '817263812',
}

response = httpx.get('http://localhost:28139/vc/moviesmagic', params=params, headers=headers, follow_redirects=True)
