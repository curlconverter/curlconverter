import httpx

headers = {
    'Accept': 'application/vnd.go.cd.v4+json',
    'Content-Type': 'application/json',
}

json_data = {
    'hostname': 'agent02.example.com',
    'agent_config_state': 'Enabled',
    'resources': [
        'Java',
        'Linux',
    ],
    'environments': [
        'Dev',
    ],
}

response = httpx.patch(
    'http://localhost:28139/go/api/agents/adb9540a-b954-4571-9d9b-2f330739d4da',
    headers=headers,
    json=json_data,
    auth=('username', 'password'),
)

# Note: json_data will not be serialized by httpx
# exactly as it was in the original request.
#content = '{\n        "hostname": "agent02.example.com",\n        "agent_config_state": "Enabled",\n        "resources": ["Java","Linux"],\n        "environments": ["Dev"]\n        }'
#response = httpx.patch(
#    'http://localhost:28139/go/api/agents/adb9540a-b954-4571-9d9b-2f330739d4da',
#    headers=headers,
#    content=content,
#    auth=('username', 'password'),
#)
