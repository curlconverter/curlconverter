import httpx

data = {
    'data1': 'data1',
    'data2': 'data2',
    'data3': 'data3',
}

response = httpx.post('http://localhost:28139/post', data=data)
