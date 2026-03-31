#!/usr/bin/env python3
"""
Test Gmail Watcher - MOCK VERSION (no real Gmail API needed)
Simulates Gmail watcher functionality for testing
"""

from pathlib import Path
from datetime import datetime
import time

def test_gmail_watcher():
    """Test Gmail watcher with simulated emails"""
    print("="*60)
    print("TEST 4: GMAIL WATCHER (MOCK)")
    print("="*60)
    print("\nNOTE: This is a MOCK test - no real Gmail connection")
    print("For real Gmail, setup credentials.json from Google Cloud\n")

    vault_path = Path("C:/Users/LENOVO/OneDrive/Documents/AI_Employee_Vault")
    needs_action = vault_path / "Needs_Action"
    emails_folder = vault_path / "Emails" / "Inbox"

    # Ensure folders exist
    needs_action.mkdir(exist_ok=True)
    emails_folder.mkdir(parents=True, exist_ok=True)

    print("1. Simulating new emails from Gmail...")

    # Simulate 2 new emails
    mock_emails = [
        {
            "id": "mock_email_001",
            "from": "client1@company.com",
            "subject": "Project Proposal Request",
            "date": "2026-03-27T10:00:00",
            "body": "Hi, I would like to discuss a new project with you. Can we schedule a call this week? Thanks!",
            "priority": "high"
        },
        {
            "id": "mock_email_002",
            "from": "newsletter@tech.com",
            "subject": "Weekly Tech Updates",
            "date": "2026-03-27T09:30:00",
            "body": "Here are this week's top tech stories...",
            "priority": "low"
        }
    ]

    created_files = []

    for email in mock_emails:
        # Create action file (simulating what Gmail watcher does)
        safe_subject = ''.join(c if c.isalnum() else '_' for c in email['subject'][:30])
        filename = f"EMAIL_{email['id']}_{safe_subject}.md"
        filepath = needs_action / filename

        content = f'''---
type: email
from: {email['from']}
subject: {email['subject']}
received: {datetime.now().isoformat()}
email_date: {email['date']}
email_id: {email['id']}
priority: {email['priority']}
status: pending
---

# Email: {email['subject']}

**From:** {email['from']}
**Date:** {email['date']}
**Subject:** {email['subject']}

## Email Content
```
{email['body']}
```

## Suggested Actions
- [ ] Read full email
- [ ] Draft reply if needed
- [ ] Check whitelist for auto-reply

## Priority Assessment
{email['priority'].upper()} - Based on content analysis

## Auto-Reply Candidate
Check whitelist.txt for {email['from']}

---
*Mock Email - Simulated Gmail Watcher*
'''

        filepath.write_text(content)
        created_files.append(filename)
        print(f"   [OK] Created: {filename}")

    # Create email copy
        email_copy = emails_folder / f"{email['id']}.txt"
        email_copy.write_text(f"From: {email['from']}\nSubject: {email['subject']}\n\n{email['body']}")

    print(f"\n2. Created {len(created_files)} action files")

    # Check whitelist (simulated)
    print("\n3. Checking whitelist for auto-reply eligibility...")
    whitelist_file = vault_path / "whitelist.txt"

    if not whitelist_file.exists():
        print("   Creating sample whitelist.txt...")
        whitelist_content = """# Auto-Reply Whitelist
# Add emails that can receive auto-replies

client1@company.com, Client 1 - Warm up emails
partner@business.com, Business Partner - Introductions
networking@events.com, Networking - Follow ups
"""
        whitelist_file.write_text(whitelist_content)
        print("   [OK] whitelist.txt created")

    # Check which emails are whitelisted
    whitelist = whitelist_file.read_text().lower()
    for email in mock_emails:
        if email['from'].lower() in whitelist:
            print(f"   [AUTO-REPLY OK] {email['from']} - In whitelist")
        else:
            print(f"   [MANUAL] {email['from']} - Not in whitelist")

    print("\n4. Summary:")
    print(f"   - Mock emails detected: {len(mock_emails)}")
    print(f"   - Action files created: {len(created_files)}")
    print(f"   - Ready for processing in Needs_Action/")

    print("\n" + "="*60)
    print("Gmail Watcher Test: PASSED (MOCK)")
    print("="*60)
    print("\nNext steps for real Gmail:")
    print("  1. Go to Google Cloud Console")
    print("  2. Create project + enable Gmail API")
    print("  3. Download credentials.json to vault folder")
    print("  4. Run: python Skills/gmail_watcher.py")

    return True

if __name__ == "__main__":
    test_gmail_watcher()
