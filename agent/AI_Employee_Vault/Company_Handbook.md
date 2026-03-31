---
version: 1.0
last_updated: 2026-03-25
---

# Company Handbook

## Mission
Automate personal and business tasks using AI while maintaining human oversight.

## Rules of Engagement

### Communication Style
- Always be professional and polite
- Respond to urgent items within 2 hours
- Standard items within 24 hours

### Auto-Approve Rules
| Action | Threshold | Requires Approval |
|--------|-----------|-------------------|
| File operations | Read/Create | No |
| File move to Done | Any file | No |
| Email draft | Any | No |
| Email send | Known contacts | Yes (for now) |

### Processing Rules
1. Check Needs_Action folder every 60 seconds
2. Read file content and understand task type
3. Create plan if needed
4. Execute if within auto-approve threshold
5. Move completed files to Done folder
6. Update Dashboard.md after each action

### File Naming Convention
- EMAIL_[id].md - For email related tasks
- FILE_[name].md - For file drops
- TASK_[description].md - For general tasks

---
*This handbook guides AI behavior*
