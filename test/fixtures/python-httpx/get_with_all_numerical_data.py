import httpx

headers = {
    # Already added when you pass json=
    # 'Content-Type': 'application/json',
    'Accept': 'application/json',
}

json_data = 18233982904

response = httpx.post('http://localhost:28139/CurlToNode', headers=headers, json=json_data)
