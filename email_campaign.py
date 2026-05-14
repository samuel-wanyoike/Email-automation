"""
Email Campaign Manager
========================
Sends partnership proposal emails from your scraped CSV.
Tracks sent emails and handles 5-day follow-ups automatically.

Usage:
    python email_campaign.py --send        # Send initial emails
    python email_campaign.py --followup    # Send follow-ups to non-replies
    python email_campaign.py --status      # View campaign status
"""

import argparse

from campaign_actions import send_initial_emails, send_followup_emails, show_status


def main():
    parser = argparse.ArgumentParser(description="Email Campaign Manager")
    parser.add_argument("--send", action="store_true", help="Send initial emails")
    parser.add_argument("--followup", action="store_true", help="Send follow-up emails")
    parser.add_argument("--status", action="store_true", help="Show campaign status")
    args = parser.parse_args()

    if args.send:
        send_initial_emails()
    elif args.followup:
        send_followup_emails()
    elif args.status:
        show_status()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
