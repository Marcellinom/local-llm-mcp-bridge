def find_keys(data, target_keys):
    result = {}

    if isinstance(data, dict):
        for k, v in data.items():
            if k in target_keys:
                result[k] = v
            if isinstance(v, dict):
                result.update(find_keys(v, target_keys))

    return result

data = {
    'tools': {
        'nmap': {
            'request_url': 'http://192.168.1.22:8888/api/tools/nmap',
            'request_type': 'POST',
            'request_body': {
                'target': '120.0.0.1',
                'scan_type': '-sS',
                'ports': '22,80,443'
            }
        }
    }
}

result = find_keys(data, {'request_url', 'request_body'})
print(result)
request_url = result.get('request_url')
request_body = result.get('request_body')

print(request_url)
print(request_body)