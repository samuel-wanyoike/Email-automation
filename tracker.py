"""
Campaign Tracker
================
Class to track campaign state, sent emails, replies, and follow-ups.
"""

import json
from datetime import datetime, timedelta
from pathlib import Path

from config import CONFIG


class CampaignTracker:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.data: dict = self._load()

    def _load(self) -> dict:
        if Path(self.filepath).exists():
            with open(self.filepath) as f:
                return json.load(f)
        return {}

    def save(self):
        with open(self.filepath, "w") as f:
            json.dump(self.data, f, indent=2, default=str)

    def record_sent(self, email_addr: str, business_name: str, subject: str):
        self.data[email_addr] = {
            "business_name": business_name,
            "subject": subject,
            "sent_at": datetime.now().isoformat(),
            "replied": False,
            "follow_up_sent": False,
            "follow_up_sent_at": None,
        }
        self.save()

    def record_followup(self, email_addr: str):
        if email_addr in self.data:
            self.data[email_addr]["follow_up_sent"] = True
            self.data[email_addr]["follow_up_sent_at"] = datetime.now().isoformat()
            self.save()

    def mark_replied(self, email_addr: str):
        if email_addr in self.data:
            self.data[email_addr]["replied"] = True
            self.save()

    def needs_followup(self, email_addr: str) -> bool:
        record = self.data.get(email_addr)
        if not record:
            return False
        if record["replied"] or record["follow_up_sent"]:
            return False
        sent_at = datetime.fromisoformat(record["sent_at"])
        return datetime.now() >= sent_at + timedelta(days=CONFIG["follow_up_days"])

    def already_contacted(self, email_addr: str) -> bool:
        return email_addr in self.data

    def get_stats(self) -> dict:
        total = len(self.data)
        replied = sum(1 for r in self.data.values() if r["replied"])
        followed_up = sum(1 for r in self.data.values() if r["follow_up_sent"])
        pending_followup = sum(1 for e in self.data if self.needs_followup(e))
        return {
            "total_sent": total,
            "replied": replied,
            "follow_ups_sent": followed_up,
            "pending_follow_up": pending_followup,
            "no_response": total - replied,
        }