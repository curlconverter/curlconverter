import requests

headers = {
    'content-type': 'multipart/form-data; boundary=X',
}

files = {
    'Subject: line: 1': (None, 'hello'),
    'file': ('Re: notes.txt', 'some text', 'text/plain'),
}

response = requests.post('http://localhost:28139/post', headers=headers, files=files)
