#!/usr/bin/env python3
"""
Gold Tier: Comprehensive Audit Logger
Logs every action taken by AI Employee for accountability and debugging
"""

import json
import datetime
import os
from pathlib import Path

# Configuration
VAULT_PATH = Path("C:/Users/LENOVO/OneDrive/Documents/AI_Employee_Vault")
AUDIT_LOG_PATH = VAULT_PATH / "Logs" / "Audit"

class AuditLogger:
    """Comprehensive audit logging for all AI Employee actions"""

    def __init__(self):
        self.audit_path = AUDIT_LOG_PATH
        self.audit_path.mkdir(parents=True, exist_ok=True)
        self.daily_log = self.audit_path / f"audit_{datetime.datetime.now().strftime('%Y%m%d')}.jsonl"

    def log(self, action_type, details, agent="AI_Employee", status="success"):
        """
        Log any action taken by the AI Employee

        Args:
            action_type: Type of action (email, file_move, post, etc.)
            details: Dictionary with action details
            agent: Which agent/skill performed the action
            status: success, failure, pending
        """
        entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "tier": "Gold",
            "agent": agent,
            "action_type": action_type,
            "status": status,
            "details": details
        }

        # Append to daily log (JSON Lines format)
        with open(self.daily_log, 'a', encoding='utf-8') as f:
            f.write(json.dumps(entry) + '\n')

        return entry

    def log_file_move(self, source, destination, reason=""):
        """Log file movement between folders"""
        return self.log("file_move", {
            "source": str(source),
            "destination": str(destination),
            "reason": reason,
            "vault_relative_source": str(Path(source).relative_to(VAULT_PATH)) if VAULT_PATH in Path(source).parents else str(source),
            "vault_relative_destination": str(Path(destination).relative_to(VAULT_PATH)) if VAULT_PATH in Path(destination).parents else str(destination)
        })

    def log_email_action(self, email_id, action, from_addr=None, subject=None, details=None):
        """Log email-related actions"""
        return self.log("email", {
            "email_id": email_id,
            "action": action,  # received, drafted, sent, archived
            "from": from_addr,
            "subject": subject,
            "extra": details or {}
        })

    def log_social_post(self, platform, post_id, action="drafted", content_preview=""):
        """Log social media actions"""
        return self.log("social_media", {
            "platform": platform,
            "post_id": post_id,
            "action": action,  # drafted, approved, posted, rejected
            "content_preview": content_preview[:100] + "..." if len(content_preview) > 100 else content_preview
        })

    def log_mcp_call(self, server_name, action, params, success=True, error=None):
        """Log MCP server calls"""
        return self.log("mcp_call", {
            "server": server_name,
            "action": action,
            "params": params,
            "success": success,
            "error": error
        }, status="success" if success else "failure")

    def log_error(self, error_type, message, context=None, recovery_action=None):
        """Log errors and recovery attempts"""
        return self.log("error", {
            "error_type": error_type,
            "message": message,
            "context": context or {},
            "recovery_action": recovery_action
        }, status="failure")

    def log_odoo_action(self, action, entity_type, entity_id, data=None):
        """Log Odoo accounting actions"""
        return self.log("odoo", {
            "action": action,  # create_invoice, create_customer, etc.
            "entity_type": entity_type,
            "entity_id": entity_id,
            "data": data or {}
        })

    def get_daily_summary(self, date=None):
        """Get summary of actions for a specific day"""
        if date is None:
            date = datetime.datetime.now()

        log_file = self.audit_path / f"audit_{date.strftime('%Y%m%d')}.jsonl"

        if not log_file.exists():
            return {"count": 0, "by_type": {}, "errors": 0}

        summary = {"count": 0, "by_type": {}, "errors": 0, "by_agent": {}}

        with open(log_file, 'r') as f:
            for line in f:
                entry = json.loads(line.strip())
                summary["count"] += 1

                # Count by action type
                action_type = entry.get("action_type", "unknown")
                summary["by_type"][action_type] = summary["by_type"].get(action_type, 0) + 1

                # Count by agent
                agent = entry.get("agent", "unknown")
                summary["by_agent"][agent] = summary["by_agent"].get(agent, 0) + 1

                # Count errors
                if entry.get("status") == "failure":
                    summary["errors"] += 1

        return summary

    def get_error_log(self, date=None):
        """Get all errors for a specific day"""
        if date is None:
            date = datetime.datetime.now()

        log_file = self.audit_path / f"audit_{date.strftime('%Y%m%d')}.jsonl"
        errors = []

        if not log_file.exists():
            return errors

        with open(log_file, 'r') as f:
            for line in f:
                entry = json.loads(line.strip())
                if entry.get("status") == "failure":
                    errors.append(entry)

        return errors


# Singleton instance
logger = AuditLogger()

if __name__ == "__main__":
    # Demo/test logging
    print("Testing Gold Tier Audit Logger...")

    logger.log_file_move(
        VAULT_PATH / "Inbox/test.txt",
        VAULT_PATH / "Done/test.txt",
        "Test file processed"
    )

    logger.log_email_action(
        email_id="test_001",
        action="received",
        from_addr="test@example.com",
        subject="Test Email"
    )

    logger.log_social_post(
        platform="LinkedIn",
        post_id="LI_001",
        action="drafted",
        content_preview="Excited to share our latest project..."
    )

    summary = logger.get_daily_summary()
    print(f"\nToday's Activity Summary:")
    print(f"Total actions: {summary['count']}")
    print(f"By type: {summary['by_type']}")
    print(f"Errors: {summary['errors']}")

    print(f"\nAudit log saved to: {logger.daily_log}")
