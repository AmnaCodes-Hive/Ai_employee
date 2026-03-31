#!/usr/bin/env python3
"""
Odoo MCP Server for AI Employee
Implements Model Context Protocol for Odoo integration using JSON-RPC API
"""

import json
import xmlrpc.client
from datetime import datetime
from pathlib import Path
from typing import Any, Optional
from dataclasses import dataclass
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class OdooConfig:
    """Odoo connection configuration"""
    url: str = "http://localhost:8069"
    database: str = "ai_employee_db"
    username: str = "admin"
    password: str = "admin"
    api_key: Optional[str] = None


class OdooMCPServer:
    """
    Model Context Protocol Server for Odoo
    Provides standardized interface for AI Employee to interact with Odoo
    """

    def __init__(self, config: OdooConfig):
        self.config = config
        self.common = None
        self.models = None
        self.uid = None
        self._authenticate()

    def _authenticate(self):
        """Authenticate with Odoo and get user ID"""
        try:
            self.common = xmlrpc.client.ServerProxy(
                f"{self.config.url}/xmlrpc/2/common"
            )
            self.models = xmlrpc.client.ServerProxy(
                f"{self.config.url}/xmlrpc/2/object"
            )

            # Use API key if available, otherwise use password
            auth_credential = self.config.api_key or self.config.password

            self.uid = self.common.authenticate(
                self.config.database,
                self.config.username,
                auth_credential,
                {}
            )

            if not self.uid:
                raise Exception("Authentication failed")

            logger.info(f"Authenticated with Odoo as user ID: {self.uid}")
        except Exception as e:
            logger.error(f"Odoo authentication error: {e}")
            raise

    # ========== Accounting Operations ==========

    def get_accounting_summary(self) -> dict:
        """Get accounting overview with key metrics"""
        try:
            # Get invoices
            invoices = self.models.execute_kw(
                self.config.database, self.uid,
                self.config.password,
                'account.move', 'search_read',
                [[('move_type', 'in', ['out_invoice', 'in_invoice'])]]
            )

            # Get payments
            payments = self.models.execute_kw(
                self.config.database, self.uid,
                self.config.password,
                'account.payment', 'search_read',
                [[]]
            )

            # Calculate totals
            total_invoiced = sum(inv.get('amount_total', 0) for inv in invoices if inv.get('move_type') == 'out_invoice')
            total_bills = sum(inv.get('amount_total', 0) for inv in invoices if inv.get('move_type') == 'in_invoice')

            # Get bank accounts
            bank_accounts = self.models.execute_kw(
                self.config.database, self.uid,
                self.config.password,
                'account.journal', 'search_read',
                [[('type', '=', 'bank')]],
                {'fields': ['name', 'current_balance']}
            )

            return {
                "total_invoiced": total_invoiced,
                "total_bills": total_bills,
                "net_position": total_invoiced - total_bills,
                "total_payments": len(payments),
                "bank_balances": bank_accounts,
                "invoice_count": len(invoices),
                "generated_at": datetime.now().isoformat()
            }
        except Exception as e:
            logger.error(f"Error getting accounting summary: {e}")
            return {"error": str(e)}

    def create_invoice(self, partner_name: str, product_name: str, amount: float,
                       description: str = "") -> dict:
        """Create a new customer invoice"""
        try:
            # Find or create partner
            partner_id = self._get_or_create_partner(partner_name)

            # Create invoice
            invoice_vals = {
                'move_type': 'out_invoice',
                'partner_id': partner_id,
                'invoice_date': datetime.now().strftime('%Y-%m-%d'),
                'invoice_line_ids': [[0, 0, {
                    'name': description or product_name,
                    'quantity': 1,
                    'price_unit': amount,
                }]]
            }

            invoice_id = self.models.execute_kw(
                self.config.database, self.uid,
                self.config.password,
                'account.move', 'create',
                [invoice_vals]
            )

            return {
                "success": True,
                "invoice_id": invoice_id,
                "message": f"Invoice created successfully for {partner_name}"
            }
        except Exception as e:
            logger.error(f"Error creating invoice: {e}")
            return {"success": False, "error": str(e)}

    def create_vendor_bill(self, partner_name: str, amount: float,
                           description: str = "") -> dict:
        """Create a vendor bill"""
        try:
            partner_id = self._get_or_create_partner(partner_name)

            bill_vals = {
                'move_type': 'in_invoice',
                'partner_id': partner_id,
                'invoice_date': datetime.now().strftime('%Y-%m-%d'),
                'invoice_line_ids': [[0, 0, {
                    'name': description,
                    'quantity': 1,
                    'price_unit': amount,
                }]]
            }

            bill_id = self.models.execute_kw(
                self.config.database, self.uid,
                self.config.password,
                'account.move', 'create',
                [bill_vals]
            )

            return {
                "success": True,
                "bill_id": bill_id,
                "message": f"Vendor bill created for {partner_name}"
            }
        except Exception as e:
            logger.error(f"Error creating vendor bill: {e}")
            return {"success": False, "error": str(e)}

    def get_invoices(self, status: str = "all") -> list:
        """Get invoices filtered by status"""
        try:
            domain = [('move_type', 'in', ['out_invoice', 'in_invoice'])]
            if status == "unpaid":
                domain.append(('payment_state', '=', 'not_paid'))
            elif status == "paid":
                domain.append(('payment_state', '=', 'paid'))

            invoices = self.models.execute_kw(
                self.config.database, self.uid,
                self.config.password,
                'account.move', 'search_read',
                [domain],
                {'fields': ['name', 'partner_id', 'amount_total', 'amount_residual',
                          'invoice_date', 'due_date', 'payment_state', 'move_type']}
            )
            return invoices
        except Exception as e:
            logger.error(f"Error getting invoices: {e}")
            return []

    def get_recent_transactions(self, days: int = 7) -> list:
        """Get recent accounting transactions"""
        try:
            cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)

            moves = self.models.execute_kw(
                self.config.database, self.uid,
                self.config.password,
                'account.move', 'search_read',
                [[('date', '>=', datetime.fromtimestamp(cutoff_date).strftime('%Y-%m-%d'))]],
                {'fields': ['name', 'date', 'partner_id', 'amount_total', 'state']}
            )
            return moves
        except Exception as e:
            logger.error(f"Error getting transactions: {e}")
            return []

    # ========== CRM Operations ==========

    def get_crm_pipeline(self) -> dict:
        """Get CRM pipeline overview"""
        try:
            stages = self.models.execute_kw(
                self.config.database, self.uid,
                self.config.password,
                'crm.stage', 'search_read',
                [[]],
                {'fields': ['name', 'probability']}
            )

            opportunities = self.models.execute_kw(
                self.config.database, self.uid,
                self.config.password,
                'crm.lead', 'search_read',
                [[('type', '=', 'opportunity')]],
                {'fields': ['name', 'partner_id', 'stage_id', 'expected_revenue', 'probability']}
            )

            total_pipeline = sum(opp.get('expected_revenue', 0) for opp in opportunities)

            return {
                "stages": stages,
                "opportunities": opportunities,
                "total_pipeline_value": total_pipeline,
                "opportunity_count": len(opportunities),
                "generated_at": datetime.now().isoformat()
            }
        except Exception as e:
            logger.error(f"Error getting CRM pipeline: {e}")
            return {"error": str(e)}

    def create_opportunity(self, name: str, partner_name: str,
                          expected_revenue: float = 0) -> dict:
        """Create a new CRM opportunity"""
        try:
            partner_id = self._get_or_create_partner(partner_name)

            opp_vals = {
                'name': name,
                'type': 'opportunity',
                'partner_id': partner_id,
                'expected_revenue': expected_revenue,
            }

            opp_id = self.models.execute_kw(
                self.config.database, self.uid,
                self.config.password,
                'crm.lead', 'create',
                [opp_vals]
            )

            return {
                "success": True,
                "opportunity_id": opp_id,
                "message": f"Opportunity '{name}' created"
            }
        except Exception as e:
            logger.error(f"Error creating opportunity: {e}")
            return {"success": False, "error": str(e)}

    # ========== Helper Methods ==========

    def _get_or_create_partner(self, name: str) -> int:
        """Get existing partner or create new one"""
        try:
            partners = self.models.execute_kw(
                self.config.database, self.uid,
                self.config.password,
                'res.partner', 'search_read',
                [[('name', '=', name)]],
                {'fields': ['id'], 'limit': 1}
            )

            if partners:
                return partners[0]['id']

            # Create new partner
            partner_id = self.models.execute_kw(
                self.config.database, self.uid,
                self.config.password,
                'res.partner', 'create',
                [{'name': name}]
            )
            return partner_id
        except Exception as e:
            logger.error(f"Error managing partner: {e}")
            raise

    def execute_action(self, action: str, params: dict) -> dict:
        """
        Execute a standardized MCP action
        """
        actions = {
            'get_accounting_summary': self.get_accounting_summary,
            'create_invoice': lambda p: self.create_invoice(
                p.get('partner_name'), p.get('product_name', ''),
                p.get('amount', 0), p.get('description', '')
            ),
            'create_vendor_bill': lambda p: self.create_vendor_bill(
                p.get('partner_name'), p.get('amount', 0),
                p.get('description', '')
            ),
            'get_invoices': lambda p: {'invoices': self.get_invoices(p.get('status', 'all'))},
            'get_recent_transactions': lambda p: {'transactions': self.get_recent_transactions(p.get('days', 7))},
            'get_crm_pipeline': self.get_crm_pipeline,
            'create_opportunity': lambda p: self.create_opportunity(
                p.get('name'), p.get('partner_name'),
                p.get('expected_revenue', 0)
            ),
        }

        if action not in actions:
            return {"error": f"Unknown action: {action}", "available_actions": list(actions.keys())}

        try:
            return actions[action](params)
        except Exception as e:
            return {"error": str(e)}


# MCP Interface Functions
def create_mcp_server(config_path: Optional[Path] = None) -> OdooMCPServer:
    """Create MCP server from config file or defaults"""
    if config_path and config_path.exists():
        with open(config_path) as f:
            config_data = json.load(f)
        config = OdooConfig(**config_data)
    else:
        config = OdooConfig()
    return OdooMCPServer(config)


if __name__ == "__main__":
    # Test the MCP server
    import sys

    # Check for config file
    config_file = Path(__file__).parent / "odoo_config.json"

    if not config_file.exists():
        print(f"Config file not found at {config_file}")
        print("Creating example config...")
        example_config = {
            "url": "http://localhost:8069",
            "database": "ai_employee_db",
            "username": "admin",
            "password": "admin"
        }
        config_file.write_text(json.dumps(example_config, indent=2))
        print(f"Example config created at {config_file}")
        print("Please update credentials and run again.")
        sys.exit(1)

    server = create_mcp_server(config_file)
    print("Connected to Odoo successfully!")

    # Test operations
    print("\n=== Accounting Summary ===")
    summary = server.get_accounting_summary()
    print(json.dumps(summary, indent=2, default=str))

    print("\n=== CRM Pipeline ===")
    pipeline = server.get_crm_pipeline()
    print(json.dumps(pipeline, indent=2, default=str))
