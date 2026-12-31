curl http://localhost:28139/post \
  -H 'content-type: multipart/form-data; boundary=X' \
  --data-raw $'--X\r\nContent-Disposition: form-data; name="Subject: line: 1"\r\n\r\nhello\r\n--X\r\nContent-Disposition: form-data; name="file"; filename="Re: notes.txt"\r\nContent-Type: text/plain\r\n\r\nsome text\r\n--X--\r\n'
