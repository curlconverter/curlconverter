from http.cookiejar import MozillaCookieJar
import httpx

cookies = MozillaCookieJar('cookies.txt')

headers = {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
}

json_data = {}

with httpx.Client(cookies=cookies) as client:
    response = client.post('http://localhost:28139', headers=headers, json=json_data)
    # Note: json_data will not be serialized by httpx
    # exactly as it was in the original request.
    #content = '{   }'
    #response = client.post('http://localhost:28139', headers=headers, content=content)
    cookies.save(ignore_discard=True, ignore_expires=True)
