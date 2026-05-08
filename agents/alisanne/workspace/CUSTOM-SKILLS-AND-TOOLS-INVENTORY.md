# Custom Skills and Tools Inventory

## Purpose
Track custom non-secret OpenClaw components that should be recoverable.

## Custom skills
Location: `~/.openclaw/skills/`

Current custom skill set:
- ella-airtable-search
- ella-email-read
- ella-email-send
- ella-google-drive-search
- ella-image-search
- ella-reverse-image-search
- ella-sms-draft-workflow
- ella-validate-airtable-phones
- ella-web-search
- ella-wordpress-pages
- ella-wordpress-social-discovery

## Local helper tools
Location: `~/.openclaw/tools/`

Non-secret helper scripts worth preserving:
- airtable/ella_airtable_search.py
- gmail-send/ella_gmail_read.py
- gmail-send/ella_gmail_send.py
- gmail-send/ella_gmail_auto_reply.py
- gmail-send/ella_gmail_auto_reply_smart.py
- google-drive/ella_drive_search.py
- google-drive/drive_helper.py
- google-sheets/ella_password_sheet_lookup.py
- google-sheets/ella_wordpress_login_check.py
- google-sheets/ella_wordpress_login_prompt.py
- image-search/ella_image_search.py
- reverse-image-search/ella_reverse_image_search.py
- twilio/validate_airtable_phones.py
- web-search/ella_web_search.py
- web-search/ella_property_research.py
- wordpress/ella_wordpress_pages.py
- wordpress/ella_wordpress_social_discovery.py
- wordpress/ella_wordpress_write_test.py

## Exclusions
Do not copy these into GitHub backup as normal files:
- `.env`
- token files
- processed runtime logs where not needed
- secret-bearing config files

## Next recommended expansion
Create a safe mirrored backup path or versioned local archive for the non-secret custom skill and helper script files.
