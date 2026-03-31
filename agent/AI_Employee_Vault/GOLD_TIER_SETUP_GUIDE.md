---
tier: Gold
date: 2026-03-28
type: setup_guide
---

# Gold Tier Phase 2 Setup Guide

Complete setup instructions for Odoo, Social Media APIs, GitHub, and Google Calendar integration.

---

## Table of Contents

1. [Odoo Community Setup](#1-odoo-community-setup)
2. [GitHub Integration](#2-github-integration)
3. [Google Calendar Setup](#3-google-calendar-setup)
4. [Social Media APIs](#4-social-media-apis)
5. [Environment Configuration](#5-environment-configuration)
6. [Testing Integration](#6-testing-integration)

---

## 1. Odoo Community Setup

### Step 1.1: Install Docker (if not installed)

```bash
# Windows - Download from:
https://docs.docker.com/desktop/install/windows-install/

# Verify installation
docker --version
docker-compose --version
```

### Step 1.2: Create Odoo Docker Compose File

Create file: `C:\odoo\docker-compose.yml`

```yaml
version: '3.1'

services:
  web:
    image: odoo:17.0  # or 18.0 when available
    depends_on:
      - db
    ports:
      - "8069:8069"
    environment:
      - HOST=db
      - USER=odoo
      - PASSWORD=myodoo
    volumes:
      - odoo-web-data:/var/lib/odoo
      - ./config:/etc/odoo
      - ./addons:/mnt/extra-addons

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=postgres
      - POSTGRES_PASSWORD=myodoo
      - POSTGRES_USER=odoo
      - PGDATA=/var/lib/postgresql/data/pgdata
    volumes:
      - odoo-db-data:/var/lib/postgresql/data/pgdata

volumes:
  odoo-web-data:
  odoo-db-data:
```

### Step 1.3: Start Odoo

```bash
cd C:\odoo
docker-compose up -d

# Wait 2-3 minutes for initialization
# Access at: http://localhost:8069
```

### Step 1.4: Initial Setup

1. Open browser: http://localhost:8069
2. Create database:
   - Database Name: `ai_employee_db`
   - Email: `admin@example.com`
   - Password: (create strong password)
   - Phone: (optional)
   - Language: English
   - Country: (your country)
   - Check "Create database"

3. Install Apps (click Install):
   - **Invoicing** (required)
   - **CRM** (optional)
   - **Sales** (optional)
   - **Project** (optional)

### Step 1.5: Configure API Access

1. Go to Settings → General Settings
2. Scroll to "Integrations" section
3. Enable "JSON-RPC API"
4. Click "Save"

### Step 1.6: Create API User (Recommended)

1. Go to Settings → Users & Companies → Users
2. Click "Create"
3. Fill in:
   - Name: `AI Employee API`
   - Email: `ai-employee@example.com`
   - Access Rights tab:
     - Invoicing: Administrator
     - Contacts: Administrator
4. Click "Save"
5. Click "Action" → "Change Password"
6. Set API password and save

### Step 1.7: Update MCP Config

Edit: `AI_Employee_Vault/MCP_Servers/odoo.json`

```json
{
  "server_name": "odoo_accounting",
  "connection": {
    "url": "http://localhost:8069",
    "database": "ai_employee_db",
    "username": "ai-employee@example.com",
    "password": "${ODOO_PASSWORD}"
  }
}
```

---

## 2. GitHub Integration

### Step 2.1: Create Personal Access Token

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Name: `AI Employee Vault`
4. Expiration: 90 days (or custom)
5. Select scopes:
   - [x] `repo` (full control of private repositories)
   - [x] `project` (manage project settings)
   - [x] `workflow` (update workflow files)

6. Click "Generate token"
7. **Copy token immediately** (you won't see it again!)

### Step 2.2: Update MCP Config

Edit: `AI_Employee_Vault/MCP_Servers/github.json`

```json
{
  "server_name": "github_issues",
  "connection": {
    "token": "${GITHUB_TOKEN}"
  }
}
```

---

## 3. Google Calendar Setup

### Step 3.1: Create Google Cloud Project

1. Go to: https://console.cloud.google.com/
2. Click "Select a project" → "New Project"
3. Project name: `AI Employee Calendar`
4. Click "Create"

### Step 3.2: Enable Calendar API

1. In project dashboard, click "Enable APIs and Services"
2. Search for "Google Calendar API"
3. Click "Enable"

### Step 3.3: Create OAuth Credentials

1. Go to "Credentials" (left sidebar)
2. Click "Create Credentials" → "OAuth client ID"
3. If asked to configure consent screen:
   - User Type: "External"
   - App name: "AI Employee"
   - User support email: (your email)
   - Developer contact: (your email)
   - Click "Save and Continue" through all tabs
   - Click "Back to Dashboard"

4. Click "Create Credentials" → "OAuth client ID" again
   - Application type: "Desktop app"
   - Name: "AI Employee Desktop"
   - Click "Create"

5. Click "Download JSON" (save as `credentials.json`)

### Step 3.4: Place Credentials

```bash
# Move downloaded file to:
C:\Users\LENOVO\.ai-employee\google-credentials.json
```

### Step 3.5: Update MCP Config

Edit: `AI_Employee_Vault/MCP_Servers/calendar.json`

```json
{
  "server_name": "google_calendar",
  "connection": {
    "calendar_id": "primary",
    "credentials_path": "C:/Users/LENOVO/.ai-employee/google-credentials.json",
    "token_path": "C:/Users/LENOVO/.ai-employee/calendar-token.json"
  }
}
```

---

## 4. Social Media APIs

### 4.1 Facebook & Instagram

#### Step 4.1.1: Create Facebook App

1. Go to: https://developers.facebook.com/
2. Click "My Apps" → "Create App"
3. App Type: "Business"
4. Fill in app details
5. Click "Create App"

#### Step 4.1.2: Add Products

1. In app dashboard, click "Add Product"
2. Find "Facebook Login" → Click "Set Up"
3. Find "Instagram Graph API" → Click "Set Up"

#### Step 4.1.3: Configure Instagram

Requirements:
- Instagram Business Account (not personal)
- Facebook Page connected to Instagram

Steps:
1. Go to https://business.facebook.com/
2. Connect Instagram account to Facebook Page
3. In app dashboard, go to "Instagram Graph API"
4. Click "Add or Remove Pages"
5. Add your Facebook Page
6. Generate token

#### Step 4.1.4: Get Tokens

```bash
# Facebook Page Access Token
# In Graph API Explorer:
# 1. Select your app
# 2. Select "Page Access Token"
# 3. Select your page
# 4. Generate token
```

#### Step 4.1.5: Update MCP Config

Edit: `AI_Employee_Vault/MCP_Servers/social.json`

```json
{
  "name": "facebook",
  "page_id": "YOUR_PAGE_ID",
  "access_token": "${FACEBOOK_ACCESS_TOKEN}"
}
```

---

### 4.2 Twitter/X

#### Step 4.2.1: Apply for Developer Account

1. Go to: https://developer.twitter.com/en/portal/dashboard
2. Sign in with Twitter account
3. Apply for Elevated access (free)
4. Wait for approval (usually instant)

#### Step 4.2.2: Create Project & App

1. In Developer Portal, click "Create Project"
2. Name: `AI Employee Project`
3. Use case: "Making automated tweets"
4. Create App within project
5. App name: `ai_employee_bot`

#### Step 4.2.3: Get API Keys

In app settings, find "Keys and Tokens":

1. **Consumer Keys** (API Key & Secret):
   - Click "Regenerate"
   - Copy both values

2. **Authentication Tokens**:
   - Click "Generate"
   - Copy Access Token and Secret

#### Step 4.2.4: Update MCP Config

Edit: `AI_Employee_Vault/MCP_Servers/social.json`

```json
{
  "name": "twitter",
  "handle": "@yourhandle",
  "api_key": "${TWITTER_API_KEY}",
  "api_secret": "${TWITTER_API_SECRET}",
  "bearer_token": "${TWITTER_BEARER_TOKEN}"
}
```

---

## 5. Environment Configuration

### Step 5.1: Create Environment File

Create: `C:\Users\LENOVO\.ai-employee\.env`

```bash
# Odoo
ODOO_PASSWORD=your_odoo_api_user_password

# GitHub
GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxxxxxx

# Google Calendar
GOOGLE_CREDENTIALS_PATH=C:/Users/LENOVO/.ai-employee/google-credentials.json
GOOGLE_TOKEN_PATH=C:/Users/LENOVO/.ai-employee/calendar-token.json

# Social Media
FACEBOOK_PAGE_ID=your_page_id
FACEBOOK_ACCESS_TOKEN=EAxxxxxxxxxxx

INSTAGRAM_ACCOUNT_ID=your_instagram_business_id
INSTAGRAM_ACCESS_TOKEN=EAxxxxxxxxxxx

TWITTER_HANDLE=@yourhandle
TWITTER_API_KEY=xxxxxxxx
TWITTER_API_SECRET=xxxxxxxx
TWITTER_BEARER_TOKEN=AAAAAAAAAxxxxxxxx
```

### Step 5.2: Install Python Dependencies

```bash
# Required packages
pip install requests google-auth-oauthlib google-auth-httplib2 facebook-sdk tweepy

# Or create requirements.txt
```

Create: `AI_Employee_Vault/requirements.txt`

```
requests>=2.28.0
google-auth-oauthlib>=0.5.0
google-auth-httplib2>=0.1.0
facebook-sdk>=3.1.0
tweepy>=4.12.0
python-dateutil>=2.8.0
```

Install:
```bash
cd AI_Employee_Vault
pip install -r requirements.txt
```

---

## 6. Testing Integration

### Test 6.1: Odoo Connection

Create: `test_odoo.py`

```python
import requests
import json

url = "http://localhost:8069/jsonrpc"
db = "ai_employee_db"
username = "ai-employee@example.com"
password = "your_password"

# Authenticate
auth_payload = {
    "jsonrpc": "2.0",
    "method": "call",
    "params": {
        "service": "common",
        "method": "authenticate",
        "args": [db, username, password, {}]
    }
}

response = requests.post(url, json=auth_payload)
uid = response.json()["result"]

if uid:
    print(f"✅ Connected to Odoo! User ID: {uid}")
else:
    print("❌ Authentication failed")
```

Run:
```bash
python test_odoo.py
```

### Test 6.2: GitHub Connection

```python
import requests
import os

token = os.getenv("GITHUB_TOKEN")
headers = {"Authorization": f"token {token}"}

response = requests.get(
    "https://api.github.com/user/repos",
    headers=headers
)

if response.status_code == 200:
    print(f"✅ GitHub connected! Repos: {len(response.json())}")
else:
    print(f"❌ GitHub error: {response.status_code}")
```

### Test 6.3: Calendar Connection

```python
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
import os

creds_path = os.getenv("GOOGLE_CREDENTIALS_PATH")

# This will open browser for first-time auth
# Token will be saved for future use

print("Calendar setup requires OAuth flow - see Skills/Gold/calendar_connector.py")
```

### Test 6.4: Social Media Connection

**Facebook:**
```python
import facebook
import os

token = os.getenv("FACEBOOK_ACCESS_TOKEN")
graph = facebook.GraphAPI(token)

me = graph.get_object("me")
print(f"✅ Facebook connected! Page: {me['name']}")
```

**Twitter:**
```python
import tweepy
import os

client = tweepy.Client(
    bearer_token=os.getenv("TWITTER_BEARER_TOKEN"),
    consumer_key=os.getenv("TWITTER_API_KEY"),
    consumer_secret=os.getenv("TWITTER_API_SECRET")
)

user = client.get_me()
print(f"✅ Twitter connected! @{user.data.username}")
```

---

## Troubleshooting

### Odoo Issues

| Problem | Solution |
|---------|----------|
| "Connection refused" | Ensure Docker is running: `docker-compose ps` |
| "Database not found" | Check database name in config |
| "Authentication failed" | Verify username/password, user must have API access |
| Port 8069 in use | Change port in docker-compose.yml: `"8070:8069"` |

### GitHub Issues

| Problem | Solution |
|---------|----------|
| "401 Unauthorized" | Token expired, regenerate in GitHub settings |
| "403 Forbidden" | Token lacks required scopes, re-create with repo+project |

### Google Calendar Issues

| Problem | Solution |
|---------|----------|
| "Access blocked" | App not verified by Google, use "Advanced" → "Go to unsafe" |
| "Token expired" | Re-run OAuth flow, delete token.json |
| "API not enabled" | Go to Google Cloud Console → Enable Calendar API |

### Social Media Issues

| Problem | Solution |
|---------|----------|
| Facebook "Page not found" | Verify Page ID, ensure token has page access |
| Instagram "Account not business" | Convert to Business/Creator account |
| Twitter "Unauthorized" | Regenerate tokens in Developer Portal |
| "Rate limit exceeded" | Wait 15 minutes, implement backoff |

---

## Next Steps After Setup

1. ✅ Verify all services connected
2. ✅ Test each MCP action manually
3. ✅ Create Skills/Gold/odoo_accounting.py
4. ✅ Create Skills/Gold/social_media_manager.py
5. ✅ Test full workflows end-to-end

---

**Setup Guide Complete!**

Start with Odoo (most important), then add others as needed.
