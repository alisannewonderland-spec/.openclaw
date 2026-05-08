---
name: ella-wordpress-social-discovery
description: Read-only authenticated WordPress endpoint discovery for frenchchateauproject.com social preview image / Open Graph / Twitter image / theme or SEO settings. Use when inspecting whether the homepage social preview image can be changed through the WordPress API. Runs /home/nate/bin/ella-wordpress-social-discovery. Makes no changes.
---

# Ella WordPress Social Discovery

Use this skill to inspect authenticated WordPress API endpoints related to homepage social preview image settings.

Run:

/home/nate/bin/ella-wordpress-social-discovery

Rules:
- Read-only only.
- Do not edit, publish, delete, or create content.
- Do not expose WordPress credentials.
- Do not read or display .env files.
- Return accessible endpoints, blocked endpoints, likely fields, and safest proposed next step.
- No live changes without explicit approval and rollback plan.
