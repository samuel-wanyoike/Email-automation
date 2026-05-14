# Email Campaign Setup Guide

## Step 1 — Get Your Gmail App Password

You need an **App Password** (NOT your Gmail login password).
This lets Python send emails through your Gmail securely.

1. Go to your Google Account → **myaccount.google.com**
2. Click **Security**
3. Under "How you sign in to Google" → enable **2-Step Verification** (required)
4. Go back to Security → scroll down → click **App Passwords**
5. Select app: **Mail** | Select device: **Windows/Mac Computer**
6. Click **Generate** → copy the 16-character password (e.g. `abcd efgh ijkl mnop`)
7. Paste it into `config.py` under `gmail_app_password`

---

## Step 2 — Enable IMAP in Gmail

So Python can check for replies:

1. Open Gmail → **Settings** (gear icon) → **See all settings**
2. Click **Forwarding and POP/IMAP** tab
3. Under IMAP Access → select **Enable IMAP**
4. Click **Save Changes**

---

## Step 3 — Edit Config in config.py

Open `config.py` and fill in the CONFIG section:

```python
CONFIG = {
    "your_name": "John Doe",                        # Your real name
    "your_email": "yourname@gmail.com",             # Your Gmail
    "gmail_app_password": "abcd efgh ijkl mnop",    # App password from Step 1
    "leads_csv": "orange_county_leads.csv",         # Your scraped CSV
    "tracker_file": "campaign_tracker.json",        # Auto-created
    "follow_up_days": 5,                            # Days before follow-up
    "daily_send_limit": 50,                         # Max per day
}
```

---

## Step 4 — Customize Your Email Templates

In `email_templates.py`, find the `initial_email()` function and edit the body:

- Replace `[YOUR SERVICE/PRODUCT]` with what you actually offer
- Replace the bullet points with your real value proposition

---

## Step 5 — Run the Campaign

```bash
# Send initial emails to all leads with emails in your CSV
python email_campaign.py --send

# Check who hasn't replied after 5 days → send follow-ups
python email_campaign.py --followup

# See campaign stats anytime
python email_campaign.py --status
```

---

## Recommended Daily Routine

| Time      | Action                                                   |
| --------- | -------------------------------------------------------- |
| Morning   | `python email_campaign.py --status` — see what's pending |
| Morning   | `python email_campaign.py --send` — send today's batch   |
| Afternoon | `python email_campaign.py --followup` — send follow-ups  |

---

## How Claude Desktop Helps

Once Gmail MCP is connected, you can ask Claude Desktop:

- _"Draft a better follow-up email for gym owners"_
- _"Check my campaign_tracker.json and tell me who needs follow-up"_
- _"Rewrite the initial email to sound more casual"_
- _"Read my leads CSV and tell me how many have emails"_

Claude can read your files directly and help you improve templates without you writing any code.

---

## Gmail Sending Limits (Stay Safe)

| Account Type     | Daily Limit |
| ---------------- | ----------- |
| Free Gmail       | 500/day     |
| Google Workspace | 2,000/day   |

The script defaults to **50/day** — well within limits and less likely to trigger spam filters.

---

## Troubleshooting

**"SMTPAuthenticationError"** → Your app password is wrong. Re-generate it.

**"Less secure app" error** → You don't need this — app passwords bypass it.

**Emails going to spam** → Warm up your account (send 10/day first week, 25 second week, 50 third week). Also personalize the subject line.

**IMAP not working** → Make sure IMAP is enabled in Gmail settings (Step 2).
