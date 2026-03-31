#!/usr/bin/env python3
"""
Test Plan.md Creation - Demonstrates planning system
"""

from pathlib import Path
from datetime import datetime

def test_plan_creation():
    """Test plan creation for complex tasks"""
    print("="*60)
    print("TEST: Plan.md Creation")
    print("="*60)

    vault_path = Path("C:/Users/LENOVO/OneDrive/Documents/AI_Employee_Vault")
    plans_folder = vault_path / "Plans"
    plans_folder.mkdir(exist_ok=True)

    print("\n1. Creating sample Plan.md...")

    # Create a sample plan
    plan_file = plans_folder / f"PLAN_client_onboarding_{datetime.now().strftime('%Y%m%d')}.md"

    content = f'''---
plan_id: PLAN-001
created: {datetime.now().isoformat()}
status: active
priority: high
type: project
source: EMAIL_client_proposal.md
---

# Plan: Client Onboarding

## Objective
Successfully onboard new client with full AI automation setup

## Steps
- [x] Initial consultation completed
- [ ] Send proposal document
- [ ] Get contract signed
- [ ] Setup automation workflows
- [ ] Training session (1 hour)
- [ ] Go-live support

## Timeline
- **Start:** {datetime.now().strftime('%Y-%m-%d')}
- **End (estimated):** 2 weeks
- **Milestones:**
  - Day 1: Proposal sent
  - Day 3: Contract signed
  - Day 7: Setup complete
  - Day 14: Go-live

## Resources Needed
- [ ] Proposal template
- [ ] Contract document
- [ ] Access to client systems
- [ ] Training materials

## Approval Required?
**Yes** - Proposal ($2,500) needs approval before sending

## Notes
- Client prefers morning meetings
- Budget confirmed: $2,500
- Timeline is flexible (+/- 3 days)

## Progress
- [25%] Step 1/4 complete
'''

    plan_file.write_text(content)
    print(f"[OK] Created: {plan_file.name}")

    # Read and display
    print("\n2. Plan content:")
    print("-"*60)
    print(content)
    print("-"*60)

    # Check all plans
    print("\n3. All plans in system:")
    plans = list(plans_folder.glob("PLAN_*.md"))
    print(f"   Total plans: {len(plans)}")
    for plan in plans:
        print(f"   - {plan.name}")

    print("\n" + "="*60)
    print("Plan Creation Test: PASSED")
    print("="*60)
    print("\nThis plan system helps with:")
    print("  - Complex multi-step tasks")
    print("  - Tracking progress")
    print("  - Managing approvals")
    print("  - Timeline management")

    return True

if __name__ == "__main__":
    test_plan_creation()
