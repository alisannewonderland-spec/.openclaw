#!/usr/bin/env python3
import json
import sys
from pathlib import Path
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = [
    'https://www.googleapis.com/auth/spreadsheets.readonly',
    'https://www.googleapis.com/auth/drive.readonly',
    'https://www.googleapis.com/auth/drive.metadata.readonly',
]
TOKEN_PATH = Path.home() / '.openclaw/credentials/google/ella-google-sheets-token.json'

PASSWORD_SHEET_HINTS = ['password', 'login', 'credential', 'access']
SENSITIVE_HEADERS = {'password','pass','pwd','secret','token','api key','apikey','client secret','refresh token','pin'}


def norm(s):
    return (s or '').strip().lower()


def find_sheet_file(drive):
    q = "mimeType='application/vnd.google-apps.spreadsheet' and trashed=false"
    files = drive.files().list(q=q, pageSize=100, fields='files(id,name,modifiedTime,webViewLink)').execute().get('files', [])
    scored = []
    for f in files:
        name = norm(f.get('name',''))
        score = sum(1 for h in PASSWORD_SHEET_HINTS if h in name)
        if score:
            scored.append((score, f))
    scored.sort(key=lambda x: (-x[0], x[1].get('name','')))
    return scored[0][1] if scored else None


def find_matches(sheets, sheet_id, tabs, query):
    q = norm(query)
    results = []
    for tab in tabs:
        res = sheets.spreadsheets().values().get(spreadsheetId=sheet_id, range=f"'{tab}'").execute()
        values = res.get('values', [])
        if not values:
            continue
        headers = values[0]
        for idx, row in enumerate(values[1:], start=2):
            padded = row + [''] * (len(headers) - len(row))
            hay = ' | '.join(norm(x) for x in padded)
            if q in hay:
                row_map = {headers[i]: padded[i] if i < len(padded) else '' for i in range(len(headers))}
                results.append((tab, idx, row_map))
    return results


def safe_cell(header, value):
    if norm(header) in SENSITIVE_HEADERS:
        return '[REDACTED]'
    return value


def main():
    args = sys.argv[1:]
    secret_mode = False
    json_mode = False
    if '--secret-json' in args:
        secret_mode = True
        json_mode = True
        args.remove('--secret-json')
    elif '--json' in args:
        json_mode = True
        args.remove('--json')

    query = ' '.join(args).strip()
    if not query:
        print('Usage: ella_password_sheet_lookup.py [--json|--secret-json] <search term>')
        sys.exit(1)
    if not TOKEN_PATH.exists():
        print(f'ERROR: Google Sheets token not found at {TOKEN_PATH}')
        sys.exit(1)

    creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)
    drive = build('drive', 'v3', credentials=creds)
    sheets = build('sheets', 'v4', credentials=creds)

    target = find_sheet_file(drive)
    if not target:
        print('ERROR: No likely password spreadsheet found in accessible Google Drive files.')
        sys.exit(1)

    sheet_id = target['id']
    meta = sheets.spreadsheets().get(spreadsheetId=sheet_id).execute()
    tabs = [s['properties']['title'] for s in meta.get('sheets', [])]
    matches = find_matches(sheets, sheet_id, tabs, query)

    if json_mode:
        out = {
            'sheetName': target.get('name'),
            'sheetId': sheet_id,
            'link': target.get('webViewLink'),
            'matches': []
        }
        for tab, idx, row_map in matches:
            item = {'tab': tab, 'row': idx, 'fields': {}}
            for h, v in row_map.items():
                if v:
                    item['fields'][h] = v if secret_mode else safe_cell(h, v)
            out['matches'].append(item)
        print(json.dumps(out))
        return

    print(f'PASSWORD SHEET: {target.get("name")}')
    print(f'Sheet ID: {sheet_id}')
    if target.get('webViewLink'):
        print(f'Link: {target.get("webViewLink")}')
    print('=' * 80)

    if not matches:
        print('No matching rows found.')
        return

    for n, (tab, idx, row_map) in enumerate(matches, start=1):
        print(f'\nMatch {n}')
        print(f'Tab: {tab}')
        print(f'Row: {idx}')
        for h, v in row_map.items():
            if v:
                print(f'{h}: {safe_cell(h, v)}')

if __name__ == '__main__':
    main()
