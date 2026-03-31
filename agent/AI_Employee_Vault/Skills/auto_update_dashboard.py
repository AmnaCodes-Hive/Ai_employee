#!/usr/bin/env python3
"""
Auto Update Dashboard - Updates Dashboard.md with real-time counts
Run this alongside watchers or schedule it
"""

import time
import logging
from pathlib import Path
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('AutoUpdate')


def count_files(folder_path):
    """Count .md files in folder"""
    if not folder_path.exists():
        return 0
    return len([f for f in folder_path.iterdir() if f.is_file() and f.suffix == '.md'])


def update_dashboard(vault_path):
    """Update Dashboard.md with current counts"""
    vault = Path(vault_path)
    dashboard = vault / 'Dashboard.md'

    # Count actual files
    inbox_count = count_files(vault / 'Inbox')
    needs_action_count = count_files(vault / 'Needs_Action')
    done_count = count_files(vault / 'Done')
    pending_approval_count = count_files(vault / 'Pending_Approval')
    plans_count = count_files(vault / 'Plans')

    # Read current dashboard
    if dashboard.exists():
        content = dashboard.read_text()
    else:
        content = ""

    # Create updated content
    new_content = f"""---
last_updated: {datetime.now().isoformat()}
status: active
---

# AI Employee Dashboard

## Current Status
- System: Active
- Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Queue Status (Real-Time)
| Folder | Count | Status |
|--------|-------|--------|
| Inbox | {inbox_count} | {'New items!' if inbox_count > 0 else 'Empty'} |
| Needs_Action | {needs_action_count} | {'Pending' if needs_action_count > 0 else 'Empty'} |
| Pending_Approval | {pending_approval_count} | {'Waiting for you' if pending_approval_count > 0 else 'Empty'} |
| Plans | {plans_count} | {'Active' if plans_count > 0 else 'None'} |
| Done | {done_count} | Completed |

## Pending Actions
{'- [ ] Process items in Needs_Action' if needs_action_count > 0 else '- All caught up!'}
{'- [ ] Review approvals in Pending_Approval' if pending_approval_count > 0 else ''}

## Recent Activity
*Auto-updated every 60 seconds*

---
*AI Employee v0.2 - Silver Tier*
"""

    # Write updated dashboard
    dashboard.write_text(new_content)
    logger.info(f"Dashboard updated - Needs_Action: {needs_action_count}, Done: {done_count}")


def run_updater(vault_path, interval=60):
    """Run continuous updates"""
    logger.info(f"Dashboard auto-updater started (every {interval}s)")

    try:
        while True:
            update_dashboard(vault_path)
            time.sleep(interval)
    except KeyboardInterrupt:
        logger.info("Dashboard updater stopped")


if __name__ == "__main__":
    import sys

    vault_path = sys.argv[1] if len(sys.argv) > 1 else "C:/Users/LENOVO/OneDrive/Documents/AI_Employee_Vault"

    # Update once immediately
    update_dashboard(vault_path)

    # Then keep updating
    run_updater(vault_path)
