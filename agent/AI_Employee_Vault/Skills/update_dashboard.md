# Skill: Update Dashboard

## Description
Update the Dashboard.md with current system status, queue counts, and recent activity.

## When to Use
- After processing tasks
- When system status changes
- Periodic status updates

## Instructions

### Step 1: Gather Data
1. Count files in Inbox folder
2. Count files in Needs_Action folder
3. Count files in Done folder
4. Read last 5 completed items from Done folder

### Step 2: Update Dashboard.md

Update these sections:

**Queue Status Table:**
| Folder | Count |
|--------|-------|
| Inbox | [count] |
| Needs_Action | [count] |
| Done | [count] |

**Recent Activity:**
- Add new activity entries with timestamp
- Keep last 10 entries

**Last Updated:**
- Update timestamp

### Step 3: Write Changes
- Write updated content back to Dashboard.md
- Preserve frontmatter

## Example

Input Dashboard.md:
```
## Queue Status
| Folder | Count |
|--------|-------|
| Inbox | 0 |
| Needs_Action | 0 |
| Done | 0 |
```

After 2 tasks processed:
```
## Queue Status
| Folder | Count |
|--------|-------|
| Inbox | 0 |
| Needs_Action | 0 |
| Done | 2 |

## Recent Activity
- [2026-03-25 10:00] Processed FILE_invoice.pdf
- [2026-03-25 09:55] Processed FILE_receipt.pdf
```
