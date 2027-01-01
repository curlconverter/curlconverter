$headers = @{
    "X-Path" = "C:\\dir\\file"
}
$response = Invoke-WebRequest -Uri "http://localhost:28139/post" `
    -Method Post `
    -Headers $headers `
    -ContentType "application/x-www-form-urlencoded" `
    -Body 'it''s Bob''s'
