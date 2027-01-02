curl 'http://localhost:28139/upload' \
  -H 'Accept: application/json' \
  -H 'Content-Type: MULTIPART/FORM-DATA; charset=utf-8; boundary=customboundary' \
  -F 'field=value'
