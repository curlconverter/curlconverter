import requests

data = {
    'foo': 'bar',
}

response = requests.post('http://localhost:28139/', data=data)
