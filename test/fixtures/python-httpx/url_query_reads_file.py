import httpx

params = {
    'name': open('myfile.jpg').read(),
}

response = httpx.get('http://localhost:28139', params=params)
response = httpx.get('http://localhost:28139/?prmsare=perurl&secondparam=yesplease', params=params)
response = httpx.get('http://localhost:28139?trailingamper=shouldwork&', params=params)
response = httpx.get('http://localhost:28139?noequalshouldnt', params=params)
