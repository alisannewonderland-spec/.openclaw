#!/usr/bin/env python3
import getpass
import requests

LOGIN_URL = 'https://frenchchateauproject.com/wp-login.php'
REDIRECT = 'https://frenchchateauproject.com/wp-admin/'

username = input('WordPress username/email: ').strip()
password = getpass.getpass('WordPress password (hidden): ')

sess = requests.Session()
sess.get(LOGIN_URL, timeout=20)
payload = {
    'log': username,
    'pwd': password,
    'rememberme': 'forever',
    'wp-submit': 'Log In',
    'redirect_to': REDIRECT,
    'testcookie': '1',
}
resp = sess.post(LOGIN_URL, data=payload, timeout=20, allow_redirects=True)
text = resp.text.lower()
confirm_gate = 'action=confirm_admin_email' in resp.url
success = ('/wp-admin/' in resp.url or 'dashboard' in text) and 'login_error' not in text and not confirm_gate
if success:
    print('\nRESULT: SUCCESS')
elif confirm_gate:
    print('\nRESULT: PARTIAL_SUCCESS')
else:
    print('\nRESULT: FAILED')
print('Final URL:', resp.url)
if confirm_gate:
    print('Reason: credentials likely accepted, but WordPress is gating access through confirm_admin_email.')
elif not success:
    if 'login_error' in text or 'incorrect' in text or 'invalid' in text:
        print('Reason: login was rejected by WordPress.')
    else:
        print('Reason: unable to confirm successful dashboard access.')
