import httpx

files = {
    'file1': open('./test/fixtures/curl_commands/delete.sh', 'rb'),
    'form1': (None, 'form+data+1'),
    'form2': (None, 'form_data_2'),
}

response = httpx.patch('http://localhost:28139/patch', files=files)
