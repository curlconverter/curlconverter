import httpx

headers = {
    'X-Api-Key': '{admin_api_key}',
    'Content-Type': 'application/json',
}

params = {
    'policy_id': 'policy_id',
    'channel_ids': 'channel_id',
}

response = httpx.put('http://localhost:28139/v2/alerts_policy_channels.json', params=params, headers=headers)
