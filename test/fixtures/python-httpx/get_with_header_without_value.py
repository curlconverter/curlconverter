import httpx

headers = {
    'Content-Type': 'text/xml;charset=UTF-8',
    'getWorkOrderCancel': '',
}

response = httpx.get('http://localhost:28139/get', headers=headers)
