import time
import logging
from pathlib import Path
from datetime import datetime
import shutil

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('FileSystemWatcher')

class FileSystemWatcher:
    """Watches Inbox folder and moves files to Needs_Action"""

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.inbox = self.vault_path / 'Inbox'
        self.needs_action = self.vault_path / 'Needs_Action'
        self.processed_files = set()

        # Ensure folders exist
        self.inbox.mkdir(parents=True, exist_ok=True)
        self.needs_action.mkdir(parents=True, exist_ok=True)

        logger.info(f"Watcher initialized - Inbox: {self.inbox}")

    def check_for_new_files(self):
        """Scan Inbox for new files"""
        new_files = []

        if not self.inbox.exists():
            return new_files

        for file_path in self.inbox.iterdir():
            if file_path.is_file() and file_path.name not in self.processed_files:
                new_files.append(file_path)

        return new_files

    def create_action_file(self, source_file: Path):
        """Create action file in Needs_Action with metadata"""
        timestamp = datetime.now().isoformat()
        action_filename = f"FILE_{source_file.stem}_{int(time.time())}.md"
        action_path = self.needs_action / action_filename

        content = f'''---
type: file_drop
original_name: {source_file.name}
received: {timestamp}
status: pending
priority: medium
source: file_system
---

# File Drop: {source_file.name}

## Original File
- **Name:** {source_file.name}
- **Size:** {source_file.stat().st_size} bytes
- **Location:** `{source_file}`

## Suggested Actions
- [ ] Review file contents
- [ ] Process or categorize
- [ ] Move to Done when complete

## Notes
_File dropped in Inbox folder_
'''

        action_path.write_text(content)
        self.processed_files.add(source_file.name)

        logger.info(f"Created action file: {action_path.name}")
        return action_path

    def run(self, check_interval: int = 5):
        """Main loop - continuously watch Inbox"""
        logger.info(f"Starting FileSystemWatcher (checking every {check_interval}s)")

        try:
            while True:
                new_files = self.check_for_new_files()

                for file in new_files:
                    try:
                        self.create_action_file(file)
                        logger.info(f"Detected new file: {file.name}")
                    except Exception as e:
                        logger.error(f"Error processing {file.name}: {e}")

                time.sleep(check_interval)

        except KeyboardInterrupt:
            logger.info("Watcher stopped by user")

if __name__ == "__main__":
    import sys

    # Default vault path - change as needed
    vault_path = sys.argv[1] if len(sys.argv) > 1 else "C:/Users/LENOVO/OneDrive/Documents/AI_Employee_Vault"

    watcher = FileSystemWatcher(vault_path)
    watcher.run()
