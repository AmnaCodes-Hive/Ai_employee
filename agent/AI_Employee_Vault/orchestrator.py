"""
Orchestrator - Main script to run the AI Employee Bronze Tier
Usage: python orchestrator.py [command]
"""

import sys
import subprocess
from pathlib import Path

def show_help():
    print("""
AI Employee - Bronze Tier Commands:

1. Start Watcher:
   python orchestrator.py watch

2. Process Tasks:
   python orchestrator.py process

3. Test File Drop:
   python orchestrator.py test-drop

4. Show Status:
   python orchestrator.py status

For full automation, run the watcher in background:
   python orchestrator.py watch

Then use Claude Code to process tasks:
   claude /process-tasks
""")

def start_watcher():
    """Start the file system watcher"""
    vault_path = Path.home() / "OneDrive" / "Documents" / "AI_Employee_Vault"
    script_path = vault_path / "Skills" / "filesystem_watcher.py"

    print(f"Starting watcher for vault: {vault_path}")
    print(f"Drop files in: {vault_path / 'Inbox'}")
    print("Press Ctrl+C to stop\n")

    try:
        subprocess.run([sys.executable, str(script_path), str(vault_path)])
    except KeyboardInterrupt:
        print("\nWatcher stopped")

def process_tasks():
    """Placeholder - this would trigger Claude to process tasks"""
    print("""
To process tasks, ask Claude:

  "Process pending tasks in Needs_Action folder"

Claude will:
1. Read files in Needs_Action
2. Execute tasks per Company_Handbook rules
3. Update Dashboard
4. Move completed files to Done
""")

def test_file_drop():
    """Create a test file in Inbox"""
    vault_path = Path.home() / "OneDrive" / "Documents" / "AI_Employee_Vault"
    inbox = vault_path / "Inbox"
    inbox.mkdir(exist_ok=True)

    test_file = inbox / f"test_invoice_{int(__import__('time').time())}.txt"
    test_file.write_text("This is a test invoice file.\nAmount: $100.00\nClient: ABC Corp")

    print(f"Test file created: {test_file.name}")
    print("The watcher should detect this and create an action file in Needs_Action")

def show_status():
    """Show current vault status"""
    vault_path = Path.home() / "OneDrive" / "Documents" / "AI_Employee_Vault"

    folders = {
        'Inbox': vault_path / 'Inbox',
        'Needs_Action': vault_path / 'Needs_Action',
        'Done': vault_path / 'Done'
    }

    print("\n=== AI Employee Status ===")
    for name, path in folders.items():
        count = len(list(path.glob('*')))
        print(f"  {name}: {count} items")
    print("\nDashboard: Dashboard.md")
    print("Handbook: Company_Handbook.md")
    print("=" * 30)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        show_help()
        sys.exit(0)

    command = sys.argv[1]

    if command == "watch":
        start_watcher()
    elif command == "process":
        process_tasks()
    elif command == "test-drop":
        test_file_drop()
    elif command == "status":
        show_status()
    else:
        show_help()
