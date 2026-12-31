from http.cookiejar import MozillaCookieJar
import httpx

cookies = MozillaCookieJar('cookie.txt')

response = httpx.get('http://localhost:28139/', cookies=cookies)
