"""
Scheduler - Manages recurring tasks for AI Employee
Runs on Windows Task Scheduler or cron
"""

import time
import logging
import schedule
from pathlib import Path
from datetime import datetime
from threading import Thread

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('Scheduler')


class TaskScheduler:
    """Schedules recurring AI Employee tasks"""

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.schedule_folder = self.vault_path / 'Schedule'
        self.schedule_folder.mkdir(exist_ok=True)

        self.setup_default_schedule()

    def setup_default_schedule(self):
        """Setup default recurring tasks"""

        # Every hour: Check for new tasks
        schedule.every().hour.do(self.check_needs_action)

        # Every 2 hours: Check Gmail
        schedule.every(2).hours.do(self.check_gmail)

        # Daily at 9 AM: Generate LinkedIn post
        schedule.every().day.at("09:00").do(self.generate_linkedin_post)

        # Daily at 8 AM: Process approvals
        schedule.every().day.at("08:00").do(self.process_approvals)

        # Weekly on Monday at 8 AM: Weekly summary
        schedule.every().monday.at("08:00").do(self.weekly_summary)

        logger.info("Default schedule loaded")

    def check_needs_action(self):
        """Check Needs_Action folder"""
        logger.info("[SCHEDULED] Checking Needs_Action folder")
        needs_action = self.vault_path / 'Needs_Action'
        count = len(list(needs_action.glob('*.md')))
        if count > 0:
            logger.info(f"Found {count} pending tasks")
            self.update_dashboard_alert(f"{count} tasks need attention")

    def check_gmail(self):
        """Trigger Gmail check"""
        logger.info("[SCHEDULED] Checking Gmail")
        # This would trigger the Gmail watcher
        pass

    def generate_linkedin_post(self):
        """Generate daily LinkedIn post"""
        logger.info("[SCHEDULED] Generating LinkedIn post")
        # Import and run LinkedIn poster
        from linkedin_poster import LinkedInPoster
        poster = LinkedInPoster(self.vault_path)
        poster.generate_daily_post()

    def process_approvals(self):
        """Process approved items"""
        logger.info("[SCHEDULED] Processing approvals")
        approved = self.vault_path / 'Approved'
        count = len(list(approved.glob('*.md')))
        if count > 0:
            logger.info(f"Found {count} approved items to execute")

    def weekly_summary(self):
        """Generate weekly summary"""
        logger.info("[SCHEDULED] Generating weekly summary")
        # This would create a summary report

    def update_dashboard_alert(self, message):
        """Add alert to dashboard"""
        dashboard = self.vault_path / 'Dashboard.md'
        if dashboard.exists():
            content = dashboard.read_text()
            # Add alert at the top
            alert = f"\n⚠️ **ALERT ({datetime.now().strftime('%H:%M')})**: {message}\n"
            content = content.replace('## Current Status', f'## Alerts\n{alert}\n## Current Status')
            dashboard.write_text(content)

    def add_custom_task(self, task_name, interval, time_str=None):
        """Add custom scheduled task"""
        # Save to schedule file
        schedule_file = self.schedule_folder / 'custom_tasks.txt'
        with open(schedule_file, 'a') as f:
            f.write(f"{task_name},{interval},{time_str}\n")

        logger.info(f"Added custom task: {task_name}")

    def run(self):
        """Main loop - runs forever"""
        logger.info("Scheduler started. Press Ctrl+C to stop.")

        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute

        except KeyboardInterrupt:
            logger.info("Scheduler stopped by user")


if __name__ == "__main__":
    import sys

    vault_path = sys.argv[1] if len(sys.argv) > 1 else "C:/Users/LENOVO/OneDrive/Documents/AI_Employee_Vault"

    scheduler = TaskScheduler(vault_path)
    scheduler.run()
