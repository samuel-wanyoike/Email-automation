"""
Email Templates
===============
Functions to generate email templates for initial and follow-up emails.
"""

from config import CONFIG


def initial_email(business_name: str, address: str) -> tuple[str, str]:
    subject = f"Partnership Opportunity for {business_name}"
    body = f"""Hi {business_name} Team,

I hope this message finds you well. I came across your property at {address} and wanted to reach out about an exciting partnership opportunity that could benefit your tenants and visitors.

We specialize in [YOUR SERVICE/PRODUCT], and we believe properties like yours would be an excellent fit for our partnership program. Here's what we offer:

• [Benefit 1 — e.g. revenue share for referrals]
• [Benefit 2 — e.g. free installation/setup]
• [Benefit 3 — e.g. exclusive deals for your tenants]

This is completely free to get started and requires minimal effort on your part.

Would you be open to a quick 15-minute call this week to explore this further?

Looking forward to hearing from you.

Best regards,
{CONFIG['your_name']}
{CONFIG['your_email']}
"""
    return subject, body


def followup_email(business_name: str, original_subject: str) -> tuple[str, str]:
    subject = f"Re: {original_subject}"
    body = f"""Hi {business_name} Team,

I wanted to follow up on my email from a few days ago regarding a partnership opportunity for your property.

I understand you're busy, so I'll keep this brief — I truly believe this could be a great fit and would love just 15 minutes of your time.

Would any of these times work for a quick call?
• Monday or Tuesday morning
• Any day after 3 PM

If you're not the right person to contact, could you point me in the right direction?

Thanks so much for your time.

Best regards,
{CONFIG['your_name']}
{CONFIG['your_email']}
"""
    return subject, body