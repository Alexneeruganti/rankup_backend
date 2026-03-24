import requests

client_id = '3b776eb30e760765daa53770c4347f79bbabff4a8303.api.hackerearth.com'
client_secret = '0d0b8a49af6c06947e545f8f7f718cf225f052ec'

# Test HackerEarth v4
url_he = 'https://api.hackerearth.com/v4/partner/code-evaluation/submissions/'
headers_he = {
    'client-secret': client_secret,
    'Content-Type': 'application/json'
}
data_he = {
    'lang': 'PYTHON3',
    'source': 'print("Hello HE")'
}
try:
    res_he = requests.post(url_he, json=data_he, headers=headers_he)
    print("HackerEarth HTTP code:", res_he.status_code)
    import json
    print("HackerEarth Response JSON:")
    print(json.dumps(res_he.json(), indent=2))
except Exception as e:
    print('HE Error:', e)

# Test JDoodle
url_jd = 'https://api.jdoodle.com/v1/execute'
data_jd = {
    'clientId': client_id,
    'clientSecret': client_secret,
    'script': 'print("Hello JD")',
    'language': 'python3',
    'versionIndex': '3'
}
try:
    res_jd = requests.post(url_jd, json=data_jd)
    print("JDoodle:", res_jd.status_code, res_jd.text)
except Exception as e:
    print('JD Error:', e)
