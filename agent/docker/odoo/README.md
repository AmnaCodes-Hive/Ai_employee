# Odoo Community Setup for AI Employee

This Docker Compose setup runs Odoo 18.0 Community Edition with PostgreSQL for your AI Employee's accounting system.

## Quick Start

### Prerequisites
- Docker Desktop installed and running
- Docker Compose available

### Start Odoo

```bash
# Navigate to odoo directory
cd docker/odoo

# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Stop and remove volumes (reset data)
docker-compose down -v
```

### Access Odoo

- Web Interface: http://localhost:8069
- Database: PostgreSQL on port 5432

### Initial Setup

1. First time you access http://localhost:8069, you'll see the database creation page
2. Create a database:
   - Master Password: admin (or change in odoo.conf)
   - Database Name: ai_employee_db
   - Email: admin@example.com
   - Password: Your admin password
   - Phone: (optional)
   - Language: English
   - Country: Your country
3. Install Apps:
   - Invoicing
   - Accounting
   - Sales
   - Purchase
   - CRM

## Integration with AI Employee

The AI Employee connects to Odoo via JSON-RPC API (port 8069) using the Odoo MCP server.

### API Credentials
- URL: http://localhost:8069
- Database: ai_employee_db
- Username: admin@example.com (or your configured email)
- Password: Your admin password
- API Key: Generate in User Preferences → API Keys

## Data Persistence

- `odoo-web-data`: Odoo filestore (attachments, etc.)
- `odoo-db-data`: PostgreSQL database files

Both volumes persist even after `docker-compose down`. Use `docker-compose down -v` to remove them.

## Troubleshooting

### Port conflicts
If port 8069 is in use, change the port mapping in docker-compose.yml:
```yaml
ports:
  - "8070:8069"  # Maps host 8070 to container 8069
```

### Database connection issues
Check the database is running:
```bash
docker-compose ps
docker-compose logs db
```

### Reset everything
```bash
docker-compose down -v
rm -rf config/*
mkdir -p config
docker-compose up -d
```

## Security Notes

- Change the admin_passwd in odoo.conf before production use
- Use environment variables for passwords in production
- Consider using Docker secrets for production deployments
