import httpx

files = {
    'username': (None, 'davidwalsh'),
    'password': (None, 'something'),
}

response = httpx.post('http://localhost:28139/post-to-me.php', files=files)
