curl 'http://localhost:28139/' \
  -H 'content-type: multipart/form-data; boundary=----WebKitFormBoundaryaaaaa' \
  --data-raw $'------WebKitFormBoundaryaaaaa\r\nContent-Disposition: form-data; name="time_type"\r\n\r\nBILL_TIME\r\n------WebKitFormBoundaryaaaaa\r\nContent-Disposition: form-data; name="start_time"\r\n\r\n1735660800\r\n------WebKitFormBoundaryaaaaa\r\nContent-Disposition: form-data; name="end_time"\r\n\r\n1745164799\r\n------WebKitFormBoundaryaaaaa--\r\n'
