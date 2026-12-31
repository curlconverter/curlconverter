import httpx

headers = {
    'Origin': 'http://fiddle.jshell.net',
    'Content-Type': 'application/x-www-form-urlencoded',
}

data = {
    'msg1': 'value1',
    'msg2': 'value2',
}

response = httpx.request('GET', 'http://localhost:28139/echo/html/', headers=headers, data=data)
