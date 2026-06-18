# Postmark (`postmark`)

Send transactional emails via the Postmark API.

## Overview

| | |
|---|---|
| Addon ID | `postmark` |
| Category | notification |
| Channels | email |
| Version | 1.0.0 |
| Category guide | [../README.md](../README.md) |

Only **one** notification provider per channel can be active at a time.

## Enable and configure

1. Install this package under `app/addons/notifications/postmark/`
2. Open **Admin → Notifications → Postmark** at `/admin/notifications/postmark`
3. Enter your Postmark server token and verified from-address
4. Enable the provider checkbox and save

## Configuration schema

| Field | Type | Description |
|-------|------|-------------|
| `api_token` | secret | Postmark **Server API token** |
| `from_address` | string | Default **From** address (must be verified in Postmark) |

Secrets are stored in `addon_configs`, not in `.env`.

## Routes

### Admin

| Method | Path | Description |
|--------|------|-------------|
| GET | `/admin/notifications/postmark` | Config form |
| POST | `/admin/notifications/postmark/save` | Save config |

### Public API

None — core calls `send_email()` on order and account events.

## Core integration

Order and account emails are dispatched via [`app/services/notification_dispatch.py`](../../../services/notification_dispatch.py). Failures are logged and do not roll back domain state.

## Provider setup

1. Sign up at [Postmark](https://postmarkapp.com/) and create a **Server**.
2. Verify your sender domain or single **From** address under **Sender Signatures**.
3. Copy the **Server API token** from the server credentials page.
4. Paste the token and verified from-address into admin config and enable the addon.

Postmark supports **email** only. SMS and push return `channel_not_supported`.

## Package layout

```
postmark/
├── README.md
├── addon.py
├── routes.py
└── templates/
    └── postmark_config.html
```

## See also

- [Notification addon development](../README.md)
- [Oshkelosh addon guide](../../README.md)
