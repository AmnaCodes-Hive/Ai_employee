# Skill: Approval Workflow

## Description
For sensitive actions (emails, payments, social posts), create approval requests in Pending_Approval folder. Wait for human to move file to Approved before executing.

## When to Use
- Sending emails (especially to new contacts or important clients)
- Making payments over threshold
- Posting to social media
- Deleting files or data
- Any action that could have significant impact

## Instructions

### Step 1: Identify Action Type
Check Company_Handbook.md for approval thresholds:

```
Auto-Approve Rules:
- File operations (read/create): NO approval
- File move to Done: NO approval
- Email draft: NO approval
- Email send: YES - Approval required
- Social media post: YES - Approval required
- Payments > $100: YES - Approval required
```

### Step 2: Create Approval Request
If approval needed, create file in `/Pending_Approval/`:

**Filename format:** `APPROVAL_[action_type]_[recipient]_[date].md`

Example: `APPROVAL_EMAIL_client_2026-03-27.md`

**Content structure:**
```markdown
---
type: approval_request
action: [email_send/payment/social_post]
status: pending
created: YYYY-MM-DDTHH:MM:SS
expires: YYYY-MM-DDTHH:MM:SS (optional)
---

# Approval Required: [Action Description]

## Action Details
- **Type:** Email Send / Payment / Social Post / Other
- **To/Recipient:** [email or account]
- **Amount:** $[if applicable]
- **Subject:** [if email]

## Content Preview
```
[Draft content here]
```

## Reasoning
Why is this action needed? [Brief explanation]

## To Approve
1. Review content above
2. If satisfied, move this file to `/Approved/`
3. AI will execute within 1 minute

## To Reject
1. Move this file to `/Rejected/`
2. Add reason in comments
3. AI will not execute and update task

## Safety Notes
- This action will be logged
- You can cancel by rejecting
- Review carefully before approving
```

### Step 3: Notify User
Update Dashboard.md to show pending approvals:
```markdown
## Pending Approvals
⚠️ 2 actions waiting for approval
- [ ] Email to client@example.com
- [ ] LinkedIn post scheduled for 9 AM
```

### Step 4: Wait for Human
Do NOT execute action immediately.

Wait for:
- File moved to `/Approved/` → Execute action
- File moved to `/Rejected/` → Cancel action, log reason
- Timeout (24 hours) → Mark as expired, notify user

### Step 5: Execute or Cancel

**If Approved:**
1. Execute the action (send email, post, etc.)
2. Log to `/Logs/approvals_YYYY-MM-DD.json`
3. Move original task to `/Done/`
4. Update Dashboard

**If Rejected:**
1. Do not execute
2. Log rejection reason
3. Update original task status to "rejected"
4. Move original task to `/Done/` with note

## Example Approval Files

### Example 1: Email Approval
```markdown
---
type: approval_request
action: email_send
status: pending
created: 2026-03-27T10:00:00
expires: 2026-03-28T10:00:00
---

# Approval Required: Send Proposal Email

## Action Details
- **Type:** Email Send
- **To:** client@company.com
- **Subject:** Re: Project Proposal - March 2026

## Content Preview
```
Hi,

Thanks for your interest! Based on our discussion,
here's the proposal:

Project: AI Automation Setup
Cost: $2,500
Timeline: 2 weeks

Let me know if you have questions!

Best regards
```

## Reasoning
This is a new client inquiry. Proposal is within
standard pricing. Client mentioned budget approval
already secured.

## To Approve
Move to /Approved/ folder

## To Reject
Move to /Rejected/ folder with reason
```

### Example 2: LinkedIn Post Approval
```markdown
---
type: approval_request
action: social_post
status: pending
created: 2026-03-27T14:00:00
---

# Approval Required: LinkedIn Post

## Action Details
- **Platform:** LinkedIn
- **Scheduled:** 2026-03-28 09:00 AM

## Content Preview
```
Excited to announce our new AI automation service! 🚀

Helping businesses save 10+ hours per week with
intelligent automation.

DM to learn more! 👇
```

## To Approve
Move to /Approved/ folder

## To Reject
Move to /Rejected/ folder
```

## Rules
1. NEVER auto-execute sensitive actions
2. Always give user time to review (minimum 5 minutes)
3. Log every approval/rejection
4. Expire old approvals (24 hours)
5. Clear, concise content previews
6. Explain WHY action is needed
