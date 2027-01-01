use LWP::UserAgent;

$ua = LWP::UserAgent->new();
$response = $ua->post(
    'http://localhost:28139/post',
    'X-Path' => 'C:\\\\dir\\\\file',
    'Content-Type' => 'application/x-www-form-urlencoded',
    Content => 'it\'s Bob\'s'
);
