"""
Gmail Watcher - Monitors Gmail inbox for new emails
Creates action files in Needs_Action folder for processing

Setup Instructions:
1. Go to Google Cloud Console: https://console.cloud.google.com
2. Create a new project
3. Enable Gmail API
4. Create OAuth 2.0 credentials
5. Download credentials.json and place in vault root
6. Run this script once to authenticate (opens browser)
"""

import os
import time
import logging
import pickle
from pathlib import Path
from datetime import datetime
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('GmailWatcher')

# Gmail API scope - read emails and modify (to mark as processed)
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']


class GmailWatcher:
    """Watches Gmail inbox and creates action files"""

    def __init__(self, vault_path: str, credentials_path: str = None):
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.emails_folder = self.vault_path / 'Emails' / 'Inbox'
        self.credentials_path = credentials_path or self.vault_path / 'credentials.json'
        self.token_path = self.vault_path / 'gmail_token.pickle'

        # Ensure folders exist
        self.needs_action.mkdir(parents=True, exist_ok=True)
        self.emails_folder.mkdir(parents=True, exist_ok=True)

        self.service = None
        self.processed_ids = self.load_processed_ids()

    def load_processed_ids(self):
        """Load already processed email IDs"""
        processed_file = self.vault_path / 'processed_emails.txt'
        if processed_file.exists():
            return set(processed_file.read_text().strip().split('\n'))
        return set()

    def save_processed_id(self, msg_id):
        """Save processed email ID"""
        self.processed_ids.add(msg_id)
        processed_file = self.vault_path / 'processed_emails.txt'
        processed_file.write_text('\n'.join(self.processed_ids))

    def authenticate(self):
        """Authenticate with Gmail API"""
        creds = None

        # Load existing token
        if self.token_path.exists():
            with open(self.token_path, 'rb') as token:
                creds = pickle.load(token)

        # If no valid credentials, get new ones
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not self.credentials_path.exists():
                    logger.error(f"credentials.json not found at {self.credentials_path}")
                    logger.info("Please download credentials from Google Cloud Console")
                    return False

                flow = InstalledAppFlow.from_client_secrets_file(
                    str(self.credentials_path), SCOPES)
                creds = flow.run_local_server(port=0)

            # Save token for future runs
            with open(self.token_path, 'wb') as token:
                pickle.dump(creds, token)

        self.service = build('gmail', 'v1', credentials=creds)
        logger.info("Successfully authenticated with Gmail")
        return True

    def check_for_new_emails(self, query='is:unread'):
        """Check for new unread emails"""
        try:
            results = self.service.users().messages().list(
                userId='me', q=query, maxResults=10
            ).execute()

            messages = results.get('messages', [])
            new_messages = []

            for msg in messages:
                if msg['id'] not in self.processed_ids:
                    new_messages.append(msg)

            return new_messages

        except HttpError as error:
            logger.error(f'Gmail API error: {error}')
            return []

    def get_email_details(self, msg_id):
        """Get full email details"""
        try:
            message = self.service.users().messages().get(
                userId='me', id=msg_id, format='full'
            ).execute()

            headers = message['payload']['headers']
            subject = self.get_header(headers, 'Subject')
            sender = self.get_header(headers, 'From')
            date = self.get_header(headers, 'Date')

            # Get body (try different parts)
            body = self.get_body(message['payload'])

            return {
                'id': msg_id,
                'subject': subject,
                'from': sender,
                'date': date,
                'body': body,
                'snippet': message.get('snippet', '')
            }

        except Exception as e:
            logger.error(f'Error getting email details: {e}')
            return None

    def get_header(self, headers, name):
        """Extract header value"""
        for header in headers:
            if header['name'] == name:
                return header['value']
        return 'Unknown'

    def get_body(self, payload):
        """Extract email body text"""
        try:
            if 'parts' in payload:
                for part in payload['parts']:
                    if part['mimeType'] == 'text/plain':
                        import base64
                        data = part['body']['data']
                        return base64.urlsafe_b64decode(data).decode('utf-8')
            else:
                if payload['mimeType'] == 'text/plain':
                    import base64
                    data = payload['body']['data']
                    return base64.urlsafe_b64decode(data).decode('utf-8')
        except Exception as e:
            logger.warning(f'Could not extract body: {e}')

        return '[Could not extract email body]'

    def create_action_file(self, email_data):
        """Create action file in Needs_Action folder"""
        timestamp = datetime.now().isoformat()
        safe_subject = ''.join(c if c.isalnum() else '_' for c in email_data['subject'][:30])
        filename = f"EMAIL_{email_data['id']}_{safe_subject}.md"
        filepath = self.needs_action / filename

        # Determine priority based on keywords
        priority = self.determine_priority(email_data)

        content = f'''---
type: email
from: {email_data['from']}
subject: {email_data['subject']}
received: {timestamp}
email_date: {email_data['date']}
email_id: {email_data['id']}
priority: {priority}
status: pending
---

# Email: {email_data['subject']}

**From:** {email_data['from']}
**Date:** {email_data['date']}
**Subject:** {email_data['subject']}

## Email Content
```
{email_data['body'][:500]}
```

## Suggested Actions
- [ ] Read full email
- [ ] Draft reply if needed
- [ ] Move to Emails/Inbox if important
- [ ] Archive after processing

## Priority Assessment
{priority.upper()} - Based on content analysis

## Auto-Reply Candidate
{self.should_auto_reply(email_data)}

---
*Email ID: {email_data['id']}*
'''

        filepath.write_text(content)
        self.save_processed_id(email_data['id'])

        # Also save a copy to Emails/Inbox
        email_copy = self.emails_folder / f"{email_data['id']}.txt"
        email_copy.write_text(f"From: {email_data['from']}\nSubject: {email_data['subject']}\n\n{email_data['body']}")

        logger.info(f"Created action file: {filename}")
        return filepath

    def determine_priority(self, email_data):
        """Determine email priority based on content"""
        text = f"{email_data['subject']} {email_data['body']}".lower()

        urgent_keywords = ['urgent', 'asap', 'important', 'action required', 'deadline']
        high_keywords = ['meeting', 'call', 'schedule', 'payment', 'invoice']

        if any(kw in text for kw in urgent_keywords):
            return 'high'
        elif any(kw in text for kw in high_keywords):
            return 'medium'
        return 'low'

    def should_auto_reply(self, email_data):
        """Check if email should be auto-replied (whitelist check)"""
        whitelist_file = self.vault_path / 'whitelist.txt'

        if not whitelist_file.exists():
            return "No whitelist configured - manual review needed"

        sender_email = email_data['from'].lower()
        whitelist = whitelist_file.read_text().lower()

        # Extract email from "Name <email@domain.com>"
        import re
        email_match = re.search(r'[\w\.-]+@[\w\.-]+', sender_email)
        if email_match:
            sender_email = email_match.group(0)

        if sender_email in whitelist:
            return "✅ YES - Sender in whitelist"
        return "❌ NO - Sender not in whitelist"

    def mark_as_read(self, msg_id):
        """Mark email as read in Gmail"""
        try:
            self.service.users().messages().modify(
                userId='me', id=msg_id,
                body={'removeLabelIds': ['UNREAD']}
            ).execute()
        except Exception as e:
            logger.warning(f'Could not mark as read: {e}')

    def run(self, check_interval: int = 60):
        """Main loop - continuously check Gmail"""
        if not self.authenticate():
            logger.error("Authentication failed")
            return

        logger.info(f"Gmail Watcher started (checking every {check_interval}s)")

        try:
            while True:
                new_emails = self.check_for_new_emails()

                for email in new_emails:
                    try:
                        details = self.get_email_details(email['id'])
                        if details:
                            self.create_action_file(details)
                            # Optionally mark as read to avoid reprocessing
                            # self.mark_as_read(email['id'])
                    except Exception as e:
                        logger.error(f"Error processing email {email['id']}: {e}")

                time.sleep(check_interval)

        except KeyboardInterrupt:
            logger.info("Gmail Watcher stopped by user")


if __name__ == "__main__":
    import sys

    vault_path = sys.argv[1] if len(sys.argv) > 1 else "C:/Users/LENOVO/OneDrive/Documents/AI_Employee_Vault"

    watcher = GmailWatcher(vault_path)
    watcher.run()
