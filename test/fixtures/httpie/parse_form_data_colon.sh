http --multipart \
  :28139/post \
  "content-type:multipart/form-data; boundary=X" \
  "Subject\\: line\\: 1"=hello \
  file="some text"
