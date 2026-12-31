import ssl
import httpx

context = ssl.create_default_context(cafile='/path/to/ca-bundle.crt')
context.load_cert_chain(certfile='/path/to/the/cert')

response = httpx.get('http://localhost:28139/', verify=context)
