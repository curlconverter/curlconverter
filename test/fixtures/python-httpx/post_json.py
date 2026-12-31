import httpx

headers = {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
}

json_data = {
    'drink': 'coffe',
}

response = httpx.post('http://localhost:28139', headers=headers, json=json_data)

# Note: json_data will not be serialized by httpx
# exactly as it was in the original request.
#content = '{ "drink": "coffe" }'
#response = httpx.post('http://localhost:28139', headers=headers, content=content)
