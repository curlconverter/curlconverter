import http from 'http';

const options = {
  hostname: 'localhost',
  port: '28139',
  path: '/api/xxxxxxxxxxxxxxxx',
  method: 'POST',
  headers: {
    'Content-Type': 'application/x-www-form-urlencoded'
  }
};

const req = http.request(options, function (res) {
  const chunks = [];

  res.on('data', function (chunk) {
    chunks.push(chunk);
  });

  res.on('end', function () {
    const body = Buffer.concat(chunks);
    console.log(body.toString());
  });
});

req.write('{"keywords":"php","page":1,"searchMode":1}');
req.end();
