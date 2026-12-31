import http.client
import json

conn = http.client.HTTPConnection('localhost:28139')
headers = {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
}
json_data = {
    'drink': 'coffe',
}
conn.request(
    'POST',
    '',
    json.dumps(json_data),
    # '{ "drink": "coffe" }',
    headers
)
response = conn.getresponse()
