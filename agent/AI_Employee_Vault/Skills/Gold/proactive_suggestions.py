#!/usr/bin/env python3
"""
Gold Tier: Proactive Suggestions Engine
Recognizes patterns and suggests actions before being asked
"""

import json
import datetime
from pathlib import Path
import re
from collections import defaultdict
import sys

sys.path.insert(0, str(Path(__file__).parent))
from audit_logger import logger

VAULT_PATH = Path("C:/Users/LENOVO/OneDrive/Documents/AI_Employee_Vault")


class ProactiveSuggestions:
    """
    Pattern recognition and proactive suggestion system
    "I noticed X, should I Y?"
    """

    def __init__(self):
        self.patterns_db = VAULT_PATH / "Gold" / "Personal" / "Patterns"
        self.patterns_db.mkdir(parents=True, exist_ok=True)
        self.suggestions_file = self.patterns_db / "suggestions.json"

        self.patterns = self._load_patterns()

    def _load_patterns(self):
        """Load learned patterns"""
        if self.suggestions_file.exists():
            with open(self.suggestions_file, 'r') as f:
                return json.load(f)
        return {
            "learned_patterns": [],
            "suggestion_history": [],
            "cross_domain_rules": []
        }

    def _save_patterns(self):
        """Save patterns to disk"""
        with open(self.suggestions_file, 'w') as f:
            json.dump(self.patterns, f, indent=2)

    def analyze_current_state(self):
        """
        Analyze current vault state and generate suggestions
        """
        suggestions = []

        # Pattern 1: Email from client → Suggest invoice creation
        suggestions.extend(self._check_client_email_pattern())

        # Pattern 2: Multiple social drafts → Suggest scheduling
        suggestions.extend(self._check_social_queue_pattern())

        # Pattern 3: Approvals building up → Suggest review time
        suggestions.extend(self._check_approval_backlog_pattern())

        # Pattern 4: End of week → Suggest CEO briefing
        suggestions.extend(self._check_weekly_briefing_pattern())

        # Pattern 5: Inbox growing → Suggest processing session
        suggestions.extend(self._check_inbox_pattern())

        # Pattern 6: Cross-domain opportunities
        suggestions.extend(self._check_cross_domain_patterns())

        return suggestions

    def _check_client_email_pattern(self):
        """Pattern: Client email received → Suggest invoice/project"""
        needs_action = VAULT_PATH / "Needs_Action"
        suggestions = []

        for email_file in needs_action.glob("EMAIL_*.md"):
            content = email_file.read_text().lower()

            # Keywords indicating potential business
            business_keywords = ['project', 'proposal', 'quote', 'invoice', 'payment', 'contract', 'work']

            if any(kw in content for kw in business_keywords):
                # Extract client info
                client_match = re.search(r'from:\s*([^@\s]+@[^\s]+)', content)
                client = client_match.group(1) if client_match else "Unknown"

                suggestions.append({
                    "type": "business_opportunity",
                    "priority": "high",
                    "trigger": f"Client email from {client}",
                    "suggestion": f"Create Odoo contact and project for {client}",
                    "action": "Run client onboarding workflow",
                    "file": str(email_file.name)
                })

        return suggestions

    def _check_social_queue_pattern(self):
        """Pattern: Multiple social posts pending → Suggest scheduling"""
        social_pending = VAULT_PATH / "Pending_Approval"
        social_files = list(social_pending.glob("*LINKEDIN*")) + list(social_pending.glob("*SOCIAL*"))

        if len(social_files) >= 3:
            return [{
                "type": "social_queue",
                "priority": "medium",
                "trigger": f"{len(social_files)} social posts pending approval",
                "suggestion": "Schedule social media review session",
                "action": "Review and approve pending social posts",
                "estimated_time": "15 minutes"
            }]

        return []

    def _check_approval_backlog_pattern(self):
        """Pattern: Approvals building up → Suggest review"""
        pending = VAULT_PATH / "Pending_Approval"
        count = len(list(pending.glob("*.md")))

        if count >= 5:
            return [{
                "type": "approval_backlog",
                "priority": "high",
                "trigger": f"{count} items waiting for approval",
                "suggestion": "Schedule approval review session",
                "action": "Process Pending_Approval folder",
                "urgency": "Items may be time-sensitive"
            }]

        return []

    def _check_weekly_briefing_pattern(self):
        """Pattern: Monday morning → Suggest CEO briefing"""
        today = datetime.datetime.now()

        if today.weekday() == 0:  # Monday
            # Check if briefing already generated this week
            briefing_path = VAULT_PATH / "Gold" / "CEO_Briefings"
            this_week = today.strftime("%Y%m%d")

            existing = list(briefing_path.glob(f"CEO_Briefing_{this_week[:6]}*.md"))

            if not existing:
                return [{
                    "type": "weekly_briefing",
                    "priority": "medium",
                    "trigger": "It's Monday - start of business week",
                    "suggestion": "Generate CEO Weekly Briefing",
                    "action": "Run: python Skills/Gold/ceo_briefing.py",
                    "benefits": ["Review past week", "Plan current week", "Identify priorities"]
                }]

        return []

    def _check_inbox_pattern(self):
        """Pattern: Inbox growing → Suggest processing"""
        inbox = VAULT_PATH / "Inbox"
        count = len([f for f in inbox.iterdir() if f.is_file()])

        if count >= 10:
            return [{
                "type": "inbox_overflow",
                "priority": "medium",
                "trigger": f"{count} files in Inbox",
                "suggestion": "Process Inbox to keep system clean",
                "action": "Review and categorize Inbox items"
            }]

        return []

    def _check_cross_domain_patterns(self):
        """
        Cross-domain pattern recognition
        Personal ↔ Business integration suggestions
        """
        suggestions = []

        # Pattern: Personal expense > threshold → Business expense?
        personal_finance = VAULT_PATH / "Gold" / "Personal" / "Finance"
        if personal_finance.exists():
            recent_expenses = list(personal_finance.glob("expense_*.md"))
            for expense in recent_expenses[-5:]:  # Check last 5
                content = expense.read_text()
                if 'amount' in content.lower():
                    # Check if might be business deductible
                    business_keywords = ['office', 'software', 'equipment', 'travel', 'meal', 'client']
                    if any(kw in content.lower() for kw in business_keywords):
                        suggestions.append({
                            "type": "cross_domain",
                            "priority": "low",
                            "trigger": f"Expense: {expense.name}",
                            "suggestion": "Consider moving to Business expenses",
                            "action": "Review and potentially move to Odoo",
                            "domains": ["Personal", "Business"]
                        })

        # Pattern: Client meeting scheduled → Block personal time
        # (Would integrate with calendar in full implementation)

        return suggestions

    def generate_suggestion_report(self):
        """Generate formatted suggestion report"""
        suggestions = self.analyze_current_state()

        if not suggestions:
            return {
                "generated_at": datetime.datetime.now().isoformat(),
                "status": "No suggestions",
                "message": "System running smoothly - no proactive actions needed",
                "count": 0,
                "high_priority": 0,
                "suggestions": []
            }

        # Sort by priority
        priority_order = {"high": 0, "medium": 1, "low": 2}
        suggestions.sort(key=lambda x: priority_order.get(x["priority"], 3))

        return {
            "generated_at": datetime.datetime.now().isoformat(),
            "count": len(suggestions),
            "high_priority": len([s for s in suggestions if s["priority"] == "high"]),
            "suggestions": suggestions
        }

    def format_suggestions_markdown(self, report):
        """Format suggestions as markdown"""
        lines = [
            "---",
            f"generated: {report['generated_at']}",
            "type: proactive_suggestions",
            "tier: Gold",
            "---",
            "",
            "# [IDEA] Proactive Suggestions",
            "",
            f"**Generated:** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}",
            f"**Total Suggestions:** {report['count']}",
            f"**High Priority:** {report['high_priority']}",
            "",
            "---",
            ""
        ]

        if not report['suggestions']:
            lines.append("[OK] **No suggestions needed** - system running smoothly!")
        else:
            for i, s in enumerate(report['suggestions'], 1):
                emoji = {"high": "[HIGH]", "medium": "[MED]", "low": "[LOW]"}.get(s['priority'], "[NONE]")

                lines.extend([
                    f"## {emoji} Suggestion {i}: {s['type'].replace('_', ' ').title()}",
                    "",
                    f"**Priority:** {s['priority'].upper()}",
                    f"**Trigger:** {s['trigger']}",
                    f"**Suggestion:** {s['suggestion']}",
                    f"**Recommended Action:** {s['action']}",
                    ""
                ])

                if 'file' in s:
                    lines.append(f"**File:** `{s['file']}`")

                if 'benefits' in s:
                    lines.append("")
                    lines.append("**Benefits:**")
                    for benefit in s['benefits']:
                        lines.append(f"- {benefit}")

                if 'domains' in s:
                    lines.append(f"")
                    lines.append(f"**Cross-Domain:** {' ↔ '.join(s['domains'])}")

                lines.extend(["", "---", ""])

        lines.append("")
        lines.append("*Generated by AI Employee - Gold Tier Proactive Intelligence*")

        return "\n".join(lines)

    def save_suggestion_report(self):
        """Generate and save suggestion report"""
        report = self.generate_suggestion_report()

        filename = f"Suggestions_{datetime.datetime.now().strftime('%Y%m%d_%H%M')}.md"
        filepath = self.patterns_db / filename

        markdown = self.format_suggestions_markdown(report)
        filepath.write_text(markdown, encoding='utf-8')

        logger.log("proactive_suggestions", {
            "count": report["count"],
            "high_priority": report["high_priority"],
            "file": str(filename)
        })

        return filepath, report


def main():
    """Generate suggestions on demand"""
    print("[SEARCH] Analyzing patterns for proactive suggestions...\n")

    engine = ProactiveSuggestions()
    filepath, report = engine.save_suggestion_report()

    print(f"Generated {report['count']} suggestions")
    print(f"High priority: {report['high_priority']}")
    print(f"\n[DOC] Report saved: {filepath.name}")

    if report['suggestions']:
        print("\n[TARGET] Top Suggestions:")
        for s in report['suggestions'][:3]:
            emoji = {"high": "[HIGH]", "medium": "[MED]", "low": "[LOW]"}.get(s['priority'], "[NONE]")
            print(f"   {emoji} {s['suggestion'][:60]}...")

    return filepath


if __name__ == "__main__":
    main()
