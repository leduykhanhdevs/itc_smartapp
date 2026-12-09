# PostgreSQL setup

The project uses PostgreSQL through `psycopg` and reads connection values from the ignored `.env` file.

Create the database and application role from a PostgreSQL administrator account:

```sql
CREATE DATABASE itc_smartapp;
CREATE USER itc_user WITH PASSWORD 'choose-a-local-password';
ALTER DATABASE itc_smartapp OWNER TO itc_user;
GRANT ALL PRIVILEGES ON DATABASE itc_smartapp TO itc_user;
```

Set `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` in `.env`, then run:

```bash
python manage.py migrate
python manage.py createsuperuser
```

Inspect the database and its users with:

```bash
psql -h 127.0.0.1 -p "$DB_PORT" -U "$DB_USER" -d "$DB_NAME"
```

At the `psql` prompt, use `\\dt` to list tables and `SELECT username FROM auth_user;` to inspect Django users. This checkout's local PostgreSQL instance uses port `5434` because port `5432` is already occupied; change `DB_PORT` when using a different server.
