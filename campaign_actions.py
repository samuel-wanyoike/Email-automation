"""
Campaign Actions
================
Main functions for sending emails, follow-ups, and showing status.
"""

from datetime import datetime

from config import CONFIG
from tracker import CampaignTracker
from gmail_sender import GmailSender
from reply_checker import ReplyChecker
from leads import load_leads
from email_templates import initial_email, followup_email


def send_initial_emails():
    print("\n📧 Starting initial email campaign...\n")
    leads = load_leads(CONFIG["leads_csv"])
    tracker = CampaignTracker(CONFIG["tracker_file"])
    sender = GmailSender()

    sent_today = 0
    skipped = 0

    for lead in leads:
        if sent_today >= CONFIG["daily_send_limit"]:
            print(f"\n⚠  Daily limit of {CONFIG['daily_send_limit']} reached. Run again tomorrow.")
            break

        to_email = lead["email"].lower().strip()
        name = lead.get("name", "Team")

        if tracker.already_contacted(to_email):
            skipped += 1
            continue

        subject, body = initial_email(
            business_name=name,
            address=lead.get("address", "your location")
        )

        print(f"  Sending to {name[:35]:<35} ({to_email})...", end=" ")
        success = sender.send(to_email, subject, body)

        if success:
            tracker.record_sent(to_email, name, subject)
            print("✓")
            sent_today += 1
        else:
            print("✗")

    print(f"\n✅ Done. Sent: {sent_today} | Skipped (already contacted): {skipped}")


def send_followup_emails():
    print("\n🔁 Checking for follow-up emails to send...\n")
    tracker = CampaignTracker(CONFIG["tracker_file"])
    sender = GmailSender()
    checker = ReplyChecker()

    # First, check who has actually replied
    print("  📥 Checking inbox for replies...")
    replied_emails = checker.get_replied_emails()
    for em in replied_emails:
        if tracker.already_contacted(em):
            tracker.mark_replied(em)
    print(f"  Found {len(replied_emails)} emails in inbox\n")

    # Now send follow-ups to non-replies
    sent = 0
    for email_addr, record in tracker.data.items():
        if tracker.needs_followup(email_addr):
            subject, body = followup_email(
                business_name=record["business_name"],
                original_subject=record["subject"]
            )
            print(f"  Follow-up → {record['business_name'][:35]:<35} ({email_addr})...", end=" ")
            success = sender.send(email_addr, subject, body)
            if success:
                tracker.record_followup(email_addr)
                print("✓")
                sent += 1
            else:
                print("✗")

    print(f"\n✅ Follow-ups sent: {sent}")


def show_status():
    tracker = CampaignTracker(CONFIG["tracker_file"])
    stats = tracker.get_stats()

    print("\n📊 Campaign Status")
    print("─" * 40)
    print(f"  Total emails sent:      {stats['total_sent']}")
    print(f"  Replies received:       {stats['replied']}")
    print(f"  Follow-ups sent:        {stats['follow_ups_sent']}")
    print(f"  Pending follow-up:      {stats['pending_follow_up']}")
    print(f"  No response yet:        {stats['no_response']}")
    print("─" * 40)

    # Show who needs follow-up
    if stats["pending_follow_up"] > 0:
        print("\n⏰ Ready for follow-up:")
        for em, record in tracker.data.items():
            if tracker.needs_followup(em):
                sent_at = datetime.fromisoformat(record["sent_at"]).strftime("%b %d")
                print(f"  • {record['business_name'][:35]:<35} (sent {sent_at})")