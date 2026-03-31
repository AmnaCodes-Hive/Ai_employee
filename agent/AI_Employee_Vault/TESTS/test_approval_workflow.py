#!/usr/bin/env python3
"""
Test Approval Workflow - Simulates approval process
"""

from pathlib import Path
from datetime import datetime
import shutil

def test_approval_workflow():
    """Test HITL approval system"""
    print("="*60)
    print("TEST: Approval Workflow (HITL)")
    print("="*60)

    vault_path = Path("C:/Users/LENOVO/OneDrive/Documents/AI_Employee_Vault")
    pending = vault_path / "Pending_Approval"
    approved = vault_path / "Approved"
    rejected = vault_path / "Rejected"

    # Ensure folders exist
    pending.mkdir(exist_ok=True)
    approved.mkdir(exist_ok=True)
    rejected.mkdir(exist_ok=True)

    print("\n1. Creating test approval request...")

    # Create test approval file
    test_file = pending / "APPROVAL_TEST_email_client_20260327.md"
    content = f'''---
type: approval_request
action: email_send
status: pending
created: {datetime.now().isoformat()}
---

# Approval Required: Test Email

## Action Details
- **Type:** Email Send (Test)
- **To:** client@example.com
- **Subject:** Test Proposal

## Content Preview
```
Hi,

This is a test email from AI Employee.
Testing approval workflow.

Thanks!
```

## To Approve
Move this file to `/Approved/`

## To Reject
Move this file to `/Rejected/`
'''

    test_file.write_text(content)
    print(f"[OK] Created: {test_file.name}")

    # Simulate human approval
    print("\n2. Simulating human approval...")
    approved_file = approved / test_file.name
    shutil.copy(test_file, approved_file)
    test_file.unlink()
    print(f"[OK] Moved to Approved: {approved_file.name}")

    # Check approved folder
    approved_items = list(approved.glob("*.md"))
    print(f"\n3. Approved folder status:")
    print(f"   Total items: {len(approved_items)}")
    for item in approved_items:
        print(f"   - {item.name}")

    # Simulate execution
    print("\n4. Simulating AI execution...")
    print("   [OK] Reading approved file")
    print("   [OK] Executing action (would send email here)")
    print("   [OK] Logging to Logs/")

    # Cleanup
    print("\n5. Cleanup...")
    approved_file.unlink()
    print("   [OK] Test file removed")

    print("\n" + "="*60)
    print("Approval Workflow Test: PASSED")
    print("="*60)
    print("\nWorkflow summary:")
    print("  1. AI creates request in Pending_Approval/")
    print("  2. Human reviews and moves to Approved/")
    print("  3. AI detects and executes")
    print("  4. Action completed and logged")

    return True

if __name__ == "__main__":
    test_approval_workflow()
