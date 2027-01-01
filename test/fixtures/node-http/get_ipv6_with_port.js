import http from 'http';

const options = {
  hostname: '::1',
  port: '28139',
  path: '/',
  headers: {
    'User-Agent': 'test'
  }
};

const req = http.get(options, function (res) {
  const chunks = [];

  res.on('data', function (chunk) {
    chunks.push(chunk);
  });

  res.on('end', function () {
    const body = Buffer.concat(chunks);
    console.log(body.toString());
  });
});
