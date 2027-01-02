import requests

headers = {
    # requests won't add a boundary if this header is set when you pass files=
    # 'content-type': 'multipart/form-data; boundary=----WebKitFormBoundaryaaaaa',
}

files = {
    'time_type': (None, 'BILL_TIME'),
    'start_time': (None, '1735660800'),
    'end_time': (None, '1745164799'),
}

response = requests.post('http://localhost:28139/', headers=headers, files=files)
