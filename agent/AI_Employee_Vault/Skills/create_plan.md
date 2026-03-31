# Skill: Create Plan.md

## Description
When a complex task needs to be accomplished, create a structured Plan.md file in the Plans folder with step-by-step actions, timeline, and checkpoints.

## When to Use
- When processing a multi-step task from Needs_Action
- When user asks to "plan" or "create a plan"
- When task requires multiple days or approvals
- For projects that need tracking

## Instructions

### Step 1: Analyze the Task
Read the task file from Needs_Action and understand:
- What needs to be done?
- How many steps are involved?
- Are there dependencies?
- What's the timeline?

### Step 2: Create Plan File
Create file in `/Plans/` folder with format:

**Filename format:** `PLAN_[task_type]_[date]_[id].md`

**Content structure:**
```markdown
---
plan_id: PLAN-001
created: YYYY-MM-DD
status: draft
priority: high/medium/low
type: email_reply/project/task
source: [Original task file name]
---

# Plan: [Brief Title]

## Objective
What needs to be accomplished?

## Steps
- [ ] Step 1: [Action]
- [ ] Step 2: [Action]
- [ ] Step 3: [Action]

## Timeline
- Start: YYYY-MM-DD
- End (estimated): YYYY-MM-DD

## Resources Needed
- [ ] Resource 1
- [ ] Resource 2

## Checkpoints
- Checkpoint 1: [What should be done by when]
- Checkpoint 2: [What should be done by when]

## Approval Required?
Yes/No - If yes, what needs approval?

## Notes
Additional context
```

### Step 3: Update Original Task
Update the original task file in Needs_Action:
```
status: planning
plan_file: Plans/PLAN_...
```

### Step 4: Update Dashboard
Add to Dashboard.md under "Active Plans":
```
## Active Plans
| Plan | Status | Progress |
|------|--------|----------|
| PLAN-001 | In Progress | 1/4 steps |
```

## Example Plans

### Example 1: Email Reply Plan
```markdown
---
plan_id: PLAN-EMAIL-001
created: 2026-03-27
status: active
priority: medium
type: email_reply
source: EMAIL_client_proposal_abc123.md
---

# Plan: Reply to Client Proposal Request

## Objective
Send comprehensive proposal response to client

## Steps
- [x] Read client requirements
- [ ] Research similar projects
- [ ] Draft proposal document
- [ ] Get approval (if > $1000)
- [ ] Send final reply

## Timeline
- Draft by: Today
- Approval by: Tomorrow
- Send by: Day after tomorrow

## Approval Required?
Yes - If proposal value > $1000

## Notes
Client mentioned budget constraints
```

### Example 2: LinkedIn Post Plan
```markdown
---
plan_id: PLAN-SOCIAL-001
created: 2026-03-27
status: draft
priority: low
type: social_media
---

# Plan: Weekly LinkedIn Post

## Objective
Create and schedule engaging LinkedIn post

## Steps
- [ ] Choose topic from content calendar
- [ ] Write draft post
- [ ] Add relevant hashtags
- [ ] Schedule for optimal time (9 AM Tuesday)
- [ ] Monitor engagement

## Approval Required?
Yes - All social posts need approval before posting
```

## Rules
1. Always create Plans folder if not exists
2. Use clear, actionable step descriptions
3. Include realistic timelines
4. Mark dependencies between steps
5. Update plan status as steps complete
