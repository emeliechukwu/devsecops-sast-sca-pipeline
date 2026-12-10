import os
import sys
import requests

file_name = sys.argv[1]
scan_type = ''

if file_name.endswith('gitleaks.json'):
    scan_type = 'Gitleaks Scan'
elif file_name.endswith('njsscan.sarif'):
    scan_type = 'SARIF'
elif file_name.endswith('semgrep.json'):
    scan_type = 'Semgrep JSON Report'
elif file_name.endswith('retire.json'):
    scan_type = 'Retire.js Scan'
else:
    print(f'Unknown report type: {file_name}')
    sys.exit(1)

token = os.environ['DEFECTDOJO_TOKEN']
url = 'https://demo.defectdojo.org/api/v2/import-scan/'
engagement_id = int(21)

headers = {
    'Authorization': f'Token {token}'
}

data = {
    'active': True,
    'verified': False,
    'scan_type': scan_type,
    'minimum_severity': 'Info',
    'engagement': engagement_id
}

with open(file_name, 'rb') as f:
    files = {'file': (os.path.basename(file_name), f)}
    response = requests.post(url, headers=headers, data=data, files=files)

if response.status_code == 201:
    print('Scan results imported successfully')
else:
    print(f'Failed to import scan results: {response.status_code} {response.content}')
    sys.exit(1)