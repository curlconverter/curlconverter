import http.client

conn = http.client.HTTPConnection('localhost:28139')
headers = {
    'Authorization': 'Basic c29tZV91c2VybmFtZTpzb21lX3Bhc3N3b3Jk',
}
conn.request('GET', '/', headers=headers)
response = conn.getresponse()
