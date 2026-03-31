---
name: Odoo MCP Integration
skill_id: odoo_mcp
description: Connects AI Employee to Odoo Community via JSON-RPC for accounting and business operations
version: 1.0.0
tier: Gold
---

# Odoo MCP Integration

This skill enables the AI Employee to interact with Odoo Community Edition for complete business management including accounting, invoicing, CRM, and business intelligence.

## Prerequisites

1. Docker and Docker Compose installed
2. Odoo running (via docker-compose in `/docker/odoo/`)
3. Initial Odoo setup completed (database created, apps installed)

## Setup

### 1. Start Odoo Services

```bash
cd docker/odoo
docker-compose up -d
```

### 2. Configure Odoo

1. Visit http://localhost:8069
2. Create database with these settings:
   - Master Password: admin
   - Database Name: ai_employee_db
   - Email: your admin email
   - Password: secure admin password
3. Install required apps:
   - Invoicing
   - Accounting
   - Sales
   - CRM

### 3. Configure AI Employee

```bash
cp Skills/Odoo/odoo_config.json.example Skills/Odoo/odoo_config.json
```

Edit `Skills/Odoo/odoo_config.json` with your credentials.

## Available Actions

### Accounting

| Action | Description | Parameters |
|--------|-------------|------------|
| `get_accounting_summary` | Get financial overview | None |
| `create_invoice` | Create customer invoice | partner_name, amount, description |
| `create_vendor_bill` | Create vendor bill | partner_name, amount, description |
| `get_invoices` | List invoices | status (paid/unpaid/all) |
| `get_recent_transactions` | Get recent entries | days (default 7) |

### CRM

| Action | Description | Parameters |
|--------|-------------|------------|
| `get_crm_pipeline` | Get sales pipeline | None |
| `create_opportunity` | Create opportunity | name, partner_name, expected_revenue |

## Usage Examples

### Check Accounting Status
```python
from Skills.Odoo.odoo_mcp_server import create_mcp_server

server = create_mcp_server(Path("Skills/Odoo/odoo_config.json"))
summary = server.get_accounting_summary()
print(f"Net Position: ${summary['net_position']:.2f}")
```

### Create Invoice
```python
result = server.create_invoice(
    partner_name="Client ABC",
    product_name="Consulting Service",
    amount=1500.00,
    description="Monthly retainer - March 2026"
)
```

### Get Unpaid Invoices
```python
invoices = server.get_invoices(status="unpaid")
```

## Integration with CEO Briefing

The Odoo integration feeds data into the weekly CEO Briefing:
- Revenue from invoicing
- Outstanding payments
- CRM pipeline value
- Business health metrics

## Security

- Store credentials in `odoo_config.json` (gitignored)
- Use API keys instead of passwords when possible
- Docker volumes persist data securely
- Consider HTTPS for production

## Troubleshooting

### Connection Refused
- Check Odoo is running: `docker-compose ps`
- Verify port 8069 is available
- Check firewall settings

### Authentication Failed
- Verify credentials in config file
- Check database name matches
- Ensure user has API access rights

### Data Not Available
- Confirm Accounting app is installed
- Check user has accounting permissions
- Verify data exists in Odoo
