import httpx

files = {
    'image': open('image.jpg', 'rb'),
}

response = httpx.post('http://localhost:28139/targetservice', files=files)
