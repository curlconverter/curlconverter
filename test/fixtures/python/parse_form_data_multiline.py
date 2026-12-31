import requests

headers = {
    'content-type': 'multipart/form-data; boundary=----WebKitFormBoundaryABC123',
}

files = {
    'comment': (None, 'first line\r\nsecond line\r\n\r\nlast line'),
}

response = requests.post('http://localhost:28139/post', headers=headers, files=files)
