import subprocess
import httpx

command1 = subprocess.run('echo myfile.jg', shell=True, capture_output=True, text=True).stdout

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
}

content = 'foo'
with open(command1) as f:
    content += '&' + f.read().replace('\n', '').replace('\r', '')

response = httpx.post('http://localhost:28139', headers=headers, content=content.encode())
