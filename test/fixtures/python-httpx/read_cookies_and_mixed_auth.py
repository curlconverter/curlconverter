from http.cookiejar import MozillaCookieJar
import httpx

cookies = MozillaCookieJar('cookies.txt')

headers = {
    'Authorization': 'Bearer AAAAAAAAAAAA',
}

response = httpx.get('http://localhost:28139', cookies=cookies, headers=headers)
