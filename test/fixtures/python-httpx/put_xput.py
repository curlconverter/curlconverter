import httpx

headers = {
    'Content-Type': 'application/json',
}

json_data = {
    'properties': {
        'email': {
            'type': 'keyword',
        },
    },
}

response = httpx.put('http://localhost:28139/twitter/_mapping/user?pretty', headers=headers, json=json_data)

# Note: json_data will not be serialized by httpx
# exactly as it was in the original request.
#content = '{"properties": {"email": {"type": "keyword"}}}'
#response = httpx.put('http://localhost:28139/twitter/_mapping/user?pretty', headers=headers, content=content)
