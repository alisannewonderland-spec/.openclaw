#!/usr/bin/env python3
import json
import subprocess
import sys
import requests

LOOKUP = '/home/nate/bin/ella-password-sheet-lookup'
DEFAULT_EMAIL = 'alisannewonderland@gmail.com'


def get_secret_row(query):
    out = subprocess.check_output([LOOKUP, '--secret-json', query], text=True)
    data = json.loads(out)
    if not data.get('matches'):
        raise SystemExit('No matching credential row found.')
    return data['matches'][0]


def attempt(sess, login_url, username, password):
    r = sess.get(login_url, timeout=20, allow_redirects=True)
    form_url = r.url if 'wp-login.php' in r.url else 'https://frenchchateauproject.com/wp-login.php'
    payload = {
        'log': username,
        'pwd': password,
        'rememberme': 'forever',
        'wp-submit': 'Log In',
        'redirect_to': 'https://frenchchateauproject.com/wp-admin/',
        'testcookie': '1',
    }
    resp = sess.post(form_url, data=payload, timeout=20, allow_redirects=True)
    text = resp.text.lower()
    success = ('wp-admin/profile.php' in resp.url or '/wp-admin/' in resp.url) and 'login_error' not in text
    reason = 'accepted' if success else ('rejected' if ('login_error' in text or 'incorrect' in text or 'invalid' in text) else 'unconfirmed')
    return resp.url, reason


def main():
    query = ' '.join(sys.argv[1:]).strip() or 'frenchchateauproject'
    row = get_secret_row(query)
    fields = row['fields']
    login_url = fields.get('Link') or 'https://frenchchateauproject.com/wp-admin/'
    password = fields.get('password') or ''
    if not password:
        raise SystemExit('Credential row missing password.')

    candidates = []
    for key in ['username', "Nora's username is Nora", 'email', 'Email']:
        v = fields.get(key)
        if v and v not in candidates:
            candidates.append(v)
    if DEFAULT_EMAIL not in candidates:
        candidates.append(DEFAULT_EMAIL)

    print('LOGIN CHECKS')
    print('Login URL:', login_url)
    any_success = False
    for username in candidates:
        sess = requests.Session()
        final_url, reason = attempt(sess, login_url, username, password)
        status = 'SUCCESS' if reason == 'accepted' else 'FAILED'
        print(f'Username: {username} -> {status} ({reason})')
        print('Final URL:', final_url)
        if reason == 'accepted':
            any_success = True
            break
    if not any_success:
        print('Overall: no attempted username produced a confirmed login.')

if __name__ == '__main__':
    main()
