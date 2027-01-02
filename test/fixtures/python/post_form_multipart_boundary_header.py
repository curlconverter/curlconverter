import requests

headers = {
    'Accept': 'application/json',
    # requests won't add a boundary if this header is set when you pass files=
    # 'Content-Type': 'MULTIPART/FORM-DATA; charset=utf-8; boundary=customboundary',
}

files = {
    'field': (None, 'value'),
}

response = requests.post('http://localhost:28139/upload', headers=headers, files=files)
