"""
Gmail Sender
============
Class to send emails via Gmail SMTP.
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from config import CONFIG


class GmailSender:
    def __init__(self):
        self.email = CONFIG["your_email"]
        self.password = CONFIG["gmail_app_password"]

    def send(self, to: str, subject: str, body: str) -> bool:
        try:
            msg = MIMEMultipart()
            msg["From"] = f"{CONFIG['your_name']} <{self.email}>"
            msg["To"] = to
            msg["Subject"] = subject
            msg.attach(MIMEText(body, "plain"))

            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(self.email, self.password)
                server.send_message(msg)
            return True
        except Exception as e:
            print(f"    ✗ Failed to send to {to}: {e}")
            return False