import httpx

cookies = {
    'mysamplecookie': 'someValue',
    'emptycookie': '',
    'otherCookie': '2',
}

headers = {
    'accept': 'application/json',
    # 'Cookie': 'mysamplecookie=someValue; emptycookie=; otherCookie=2',
}

response = httpx.get('http://localhost:28139/cookies', cookies=cookies, headers=headers)
