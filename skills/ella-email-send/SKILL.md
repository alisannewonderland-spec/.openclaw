---
name: ella-email-send
description: Send approved internal emails from Ella's Gmail account. Use when the user asks Ella to send an internal email to Nathan, Nora, Alisanne, or Cristiano. Runs /home/nate/bin/ella-email-send recipient@example.com "Subject" "Body". Only approved internal recipients are allowed.
---

# Ella Email Send

Use this skill when Ella needs to send an internal email from Ella's Gmail account.

Run:

/home/nate/bin/ella-email-send "recipient@example.com" "Subject" "Body text"

Approved recipients only:
- nathanbatiste1976@gmail.com
- alisannewonderland@gmail.com
- arterestauration@gmail.com

Rules:
- Internal emails only.
- Do not send client emails.
- Do not send as Alisanne.
- Do not expose OAuth tokens or credentials.
- Do not read or display token files.
- Confirm recipient, subject, and body before sending unless Nathan explicitly says it is a test.
