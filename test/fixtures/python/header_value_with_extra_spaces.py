import requests

headers = {
    'Authorization': 'Bearer abc',
    'X-Trailing': 'value',
}

response = requests.get('http://localhost:28139/', headers=headers)
