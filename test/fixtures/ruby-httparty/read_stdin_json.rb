require 'httparty'

url = 'http://localhost:28139'
headers = {
  'Content-Type': 'application/json',
  'Accept': 'application/json',
}
body = STDIN.read
res = HTTParty.post(url, headers: headers, body: body)
