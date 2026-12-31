from http.cookiejar import MozillaCookieJar
import httpx

cookies = MozillaCookieJar('cookies.txt')

with httpx.Client(cookies=cookies) as client:
    response = client.get('http://localhost:28139', follow_redirects=False)
    cookies.save(ignore_discard=True, ignore_expires=True)
