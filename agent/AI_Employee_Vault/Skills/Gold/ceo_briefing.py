#!/usr/bin/env python3
"""
Gold Tier: CEO Briefing Generator
Creates weekly business summary with accounting, social, and operations status
"""

import json
import datetime
from pathlib import Path
import sys

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent))
from audit_logger import logger

# Paths
VAULT_PATH = Path("C:/Users/LENOVO/OneDrive/Documents/AI_Employee_Vault")
CEO_BRIEFINGS_PATH = VAULT_PATH / "Gold" / "CEO_Briefings"


class CEOBriefingGenerator:
    """Generate weekly CEO briefings for Gold Tier"""

    def __init__(self):
        self.briefings_path = CEO_BRIEFINGS_PATH
        self.briefings_path.mkdir(parents=True, exist_ok=True)

    def generate_weekly_briefing(self):
        """Generate comprehensive weekly CEO briefing"""

        today = datetime.datetime.now()
        week_start = today - datetime.timedelta(days=today.weekday())
        week_end = week_start + datetime.timedelta(days=6)

        briefing = {
            "generated_at": today.isoformat(),
            "period": {
                "start": week_start.strftime("%Y-%m-%d"),
                "end": week_end.strftime("%Y-%m-%d")
            },
            "sections": {}
        }

        # Gather data from all sections
        briefing["sections"]["executive_summary"] = self._get_executive_summary()
        briefing["sections"]["accounting"] = self._get_accounting_status()
        briefing["sections"]["social_media"] = self._get_social_summary()
        briefing["sections"]["operations"] = self._get_operations_summary()
        briefing["sections"]["pending_approvals"] = self._get_pending_approvals()
        briefing["sections"]["recommendations"] = self._generate_recommendations()

        # Save briefing
        filename = f"CEO_Briefing_{today.strftime('%Y%m%d')}.md"
        filepath = self.briefings_path / filename

        markdown = self._format_as_markdown(briefing)
        filepath.write_text(markdown, encoding='utf-8')

        logger.log("ceo_briefing", {
            "period": f"{week_start.date()} to {week_end.date()}",
            "file": str(filename),
            "sections": list(briefing["sections"].keys())
        })

        return filepath, briefing

    def _get_executive_summary(self):
        """Generate high-level executive summary"""
        return {
            "status": "Gold Tier Active",
            "key_metrics": {
                "tier": "Gold",
                "systems_integrated": 4,  # Odoo, GitHub, Calendar, Social
                "automations_active": True,
                "approval_queue": self._count_pending_approvals()
            },
            "highlights": [
                "Silver tier fully operational",
                "Gold tier infrastructure deployed",
                "Multiple MCP servers configured",
                "Audit logging active"
            ]
        }

    def _get_accounting_status(self):
        """Get Odoo accounting status (placeholder until Odoo is set up)"""
        return {
            "system": "Odoo Community",
            "status": "Configured (pending setup)",
            "metrics": {
                "unpaid_invoices": "N/A - Setup required",
                "monthly_revenue": "N/A - Setup required",
                "expenses_this_week": "N/A - Setup required",
                "account_balance": "N/A - Setup required"
            },
            "alerts": [
                "[WARN] Odoo not yet connected - please complete setup",
                "[INFO] Once connected, this section will show real-time data"
            ]
        }

    def _get_social_summary(self):
        """Get social media performance summary"""
        social_path = VAULT_PATH / "Gold" / "Social"

        # Count posts by platform (from existing structure)
        platforms = ["LinkedIn", "Facebook", "Instagram", "Twitter"]
        summary = {}

        for platform in platforms:
            platform_path = social_path / platform
            if platform_path.exists():
                posts = list(platform_path.glob("*.md"))
                summary[platform] = {
                    "posts_this_week": len(posts),
                    "status": "Active" if platform == "LinkedIn" else "Pending setup"
                }
            else:
                summary[platform] = {
                    "posts_this_week": 0,
                    "status": "Not configured"
                }

        return {
            "platforms": summary,
            "total_posts": sum(p.get("posts_this_week", 0) for p in summary.values()),
            "top_performer": "LinkedIn (Silver Tier active)"
        }

    def _get_operations_summary(self):
        """Get general operations status"""

        # Count items in each status folder
        inbox_count = len(list((VAULT_PATH / "Inbox").glob("*")))
        needs_action = len(list((VAULT_PATH / "Needs_Action").glob("*.md")))
        done_count = len(list((VAULT_PATH / "Done").glob("*.md")))
        plans_count = len(list((VAULT_PATH / "Plans").glob("*.md")))

        # Get audit log summary
        from audit_logger import logger
        audit_summary = logger.get_daily_summary()

        return {
            "task_pipeline": {
                "inbox": inbox_count,
                "needs_action": needs_action,
                "done_this_week": done_count,
                "active_plans": plans_count
            },
            "system_health": {
                "status": "Operational",
                "audit_actions_today": audit_summary["count"],
                "errors_today": audit_summary["errors"]
            }
        }

    def _get_pending_approvals(self):
        """Get all items waiting for approval"""
        pending_path = VAULT_PATH / "Pending_Approval"
        approved_path = VAULT_PATH / "Approved"
        rejected_path = VAULT_PATH / "Rejected"

        pending_files = list(pending_path.glob("*.md"))

        return {
            "count": len(pending_files),
            "requires_attention": len(pending_files) > 0,
            "items": [f.name for f in pending_files],
            "action": "Review Pending_Approval folder" if pending_files else "All caught up!"
        }

    def _count_pending_approvals(self):
        """Simple count for executive summary"""
        pending_path = VAULT_PATH / "Pending_Approval"
        return len(list(pending_path.glob("*.md")))

    def _generate_recommendations(self):
        """Generate AI-driven recommendations"""
        recommendations = []

        # Check pending approvals
        pending = self._count_pending_approvals()
        if pending > 5:
            recommendations.append(f"[WARN] HIGH: {pending} items waiting for approval - schedule review time")
        elif pending > 0:
            recommendations.append(f"[INFO] {pending} items in approval queue - review when convenient")

        # Check Odoo status
        recommendations.append("[CHART] Setup Odoo Community to enable accounting insights")

        # Check Gold tier progress
        recommendations.append("[TARGET] Continue Gold tier setup: configure social MCP servers")

        return recommendations

    def _format_as_markdown(self, briefing):
        """Convert briefing dict to markdown format"""

        lines = [
            "---",
            f"generated: {briefing['generated_at']}",
            f"period_start: {briefing['period']['start']}",
            f"period_end: {briefing['period']['end']}",
            "type: ceo_briefing",
            "tier: Gold",
            "---",
            "",
            f"# [CHART] CEO Weekly Briefing",
            f"**Period:** {briefing['period']['start']} to {briefing['period']['end']}",
            f"**Generated:** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}",
            "",
            "---",
            "",
            "## [TARGET] Executive Summary",
            "",
            f"**Status:** {briefing['sections']['executive_summary']['status']}",
            "",
            "### Key Metrics",
            f"- **Tier:** {briefing['sections']['executive_summary']['key_metrics']['tier']}",
            f"- **Systems Integrated:** {briefing['sections']['executive_summary']['key_metrics']['systems_integrated']}",
            f"- **Approval Queue:** {briefing['sections']['executive_summary']['key_metrics']['approval_queue']} items",
            "",
            "### Highlights",
        ]

        for highlight in briefing['sections']['executive_summary']['highlights']:
            lines.append(f"- {highlight}")

        lines.extend([
            "",
            "---",
            "",
            "## [MONEY] Accounting Status",
            "",
            f"**System:** {briefing['sections']['accounting']['system']}",
            f"**Status:** {briefing['sections']['accounting']['status']}",
            "",
            "### Metrics",
        ])

        for metric, value in briefing['sections']['accounting']['metrics'].items():
            lines.append(f"- **{metric.replace('_', ' ').title()}:** {value}")

        lines.extend([
            "",
            "### Alerts",
        ])

        for alert in briefing['sections']['accounting']['alerts']:
            lines.append(f"- {alert}")

        lines.extend([
            "",
            "---",
            "",
            "## [PHONE] Social Media Summary",
            "",
            f"**Total Posts This Week:** {briefing['sections']['social_media']['total_posts']}",
            "",
            "### By Platform",
        ])

        for platform, data in briefing['sections']['social_media']['platforms'].items():
            lines.append(f"- **{platform}:** {data['posts_this_week']} posts ({data['status']})")

        lines.extend([
            "",
            "---",
            "",
            "## [GEAR] Operations",
            "",
            "### Task Pipeline",
            f"- **Inbox:** {briefing['sections']['operations']['task_pipeline']['inbox']} items",
            f"- **Needs Action:** {briefing['sections']['operations']['task_pipeline']['needs_action']} items",
            f"- **Done This Week:** {briefing['sections']['operations']['task_pipeline']['done_this_week']} items",
            f"- **Active Plans:** {briefing['sections']['operations']['task_pipeline']['active_plans']}",
            "",
            "### System Health",
            f"- **Status:** {briefing['sections']['operations']['system_health']['status']}",
            f"- **Actions Today:** {briefing['sections']['operations']['system_health']['audit_actions_today']}",
            f"- **Errors Today:** {briefing['sections']['operations']['system_health']['errors_today']}",
            "",
            "---",
            "",
            "## [WAIT] Pending Approvals",
            "",
            f"**Count:** {briefing['sections']['pending_approvals']['count']}",
        ])

        if briefing['sections']['pending_approvals']['items']:
            lines.append("")
            lines.append("### Items:")
            for item in briefing['sections']['pending_approvals']['items']:
                lines.append(f"- {item}")

        lines.extend([
            "",
            f"**Action Required:** {briefing['sections']['pending_approvals']['action']}",
            "",
            "---",
            "",
            "## [IDEA] AI Recommendations",
            "",
        ])

        for rec in briefing['sections']['recommendations']:
            lines.append(f"- {rec}")

        lines.extend([
            "",
            "---",
            "",
            "*Generated by AI Employee - Gold Tier*",
            ""
        ])

        return "\n".join(lines)


def main():
    """Generate briefing on demand"""
    print("[TARGET] Generating Gold Tier CEO Briefing...")

    generator = CEOBriefingGenerator()
    filepath, briefing = generator.generate_weekly_briefing()

    print(f"\n[OK] Briefing generated: {filepath.name}")
    print(f"\n[CHART] Summary:")
    print(f"   - Period: {briefing['period']['start']} to {briefing['period']['end']}")
    print(f"   - Pending Approvals: {briefing['sections']['pending_approvals']['count']}")
    print(f"   - Total Social Posts: {briefing['sections']['social_media']['total_posts']}")
    print(f"   - Recommendations: {len(briefing['sections']['recommendations'])}")

    return filepath


if __name__ == "__main__":
    main()
