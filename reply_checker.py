"""
Reply Checker
=============
Class to check for email replies via Gmail IMAP.
"""

import imaplib
import email

from config import CONFIG


class ReplyChecker:
    def __init__(self):
        self.email = CONFIG["your_email"]
        self.password = CONFIG["gmail_app_password"]

    def get_replied_emails(self) -> set[str]:
        """Returns a set of email addresses that have replied to you."""
        replied = set()
        try:
            with imaplib.IMAP4_SSL("imap.gmail.com") as mail:
                mail.login(self.email, self.password)
                mail.select("inbox")

                # Search emails received in the last 30 days
                _, data = mail.search(None, "ALL")
                email_ids = data[0].split()[-200:]  # Last 200 emails

                for eid in email_ids:
                    _, msg_data = mail.fetch(eid, "(RFC822)")
                    raw = msg_data[0][1]
                    msg = email.message_from_bytes(raw)
                    sender = email.utils.parseaddr(msg["From"])[1].lower()
                    if sender:
                        replied.add(sender)

        except Exception as e:
            print(f"  ⚠ Could not check replies: {e}")
        return replied