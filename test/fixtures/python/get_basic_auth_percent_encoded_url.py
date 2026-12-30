import requests

response = requests.get('http://localhost:28139/', auth=('some@user', 'some:password'))
