require 'httparty'

url = 'http://localhost:28139/json'
headers = {
  'Content-Type': 'application/json',
  'Accept': 'application/json',
}
body = File.binread('data.json')
res = HTTParty.post(url, headers: headers, body: body)
