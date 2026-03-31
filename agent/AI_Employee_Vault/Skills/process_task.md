# Skill: Process Pending Tasks

## Description
Process files in the Needs_Action folder, execute tasks, and move completed items to Done folder.

## When to Use
- When there are files in Needs_Action folder
- When user asks to "process pending tasks"
- When automation needs to handle queued items

## Instructions

### Step 1: Check Needs_Action Folder
1. List all files in `/Needs_Action` folder
2. Read each file to understand the task

### Step 2: Process Each Task
Based on task type, take appropriate action:

**File Drop Tasks:**
- Acknowledge receipt
- Determine if any action needed
- Create summary

**Email Tasks:**
- Read email content
- Draft response if needed
- Flag for approval if sending required

**General Tasks:**
- Understand requirements
- Execute within auto-approve limits
- Request approval if needed

### Step 3: Update Dashboard
1. Read Dashboard.md
2. Update queue counts
3. Add activity entry
4. Write back Dashboard.md

### Step 4: Move to Done
1. Create completion entry in Done folder
2. Move original file from Needs_Action to Done

## Example Workflow

```
User: "Process pending tasks"

1. Check Needs_Action → Found FILE_invoice_client.md
2. Read file → It's a file drop notification
3. Process → Acknowledged, no action needed
4. Update Dashboard → Add activity: "Processed file drop"
5. Move file → Needs_Action/FILE_invoice_client.md → Done/
```

## Output
- Completion summary
- Updated Dashboard.md
- Files moved to Done folder
