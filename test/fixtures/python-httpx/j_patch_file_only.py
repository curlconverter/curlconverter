import httpx

files = {
    'file1': open('./test/fixtures/curl_commands/delete.sh', 'rb'),
}

response = httpx.patch('http://localhost:28139/patch', files=files)
