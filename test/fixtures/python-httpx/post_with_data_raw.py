import httpx

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

content = 'msg1=wow&msg2=such&msg3=@rawmsg'

response = httpx.post('http://localhost:28139/post', headers=headers, content=content)
