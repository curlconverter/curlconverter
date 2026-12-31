import ssl
import httpx

context = ssl.create_default_context(capath='/path/to/ca')
context.load_cert_chain(certfile='/path/to/cert', keyfile='/path/to/key')

response = httpx.get('https://localhost:28139', verify=context)
