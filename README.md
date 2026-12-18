# Customer Operations API

Intermediate learning project: synchronous FastAPI, SQLAlchemy 2, Pydantic, SQLite, CSV import and optional Claude integration. Fictional data only.

## Setup
Open this new folder in Cursor (WSL). Run from the project root:

```bash
conda activate ai-dev
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs. In a second terminal:

```bash
python -m scripts.import_customers data/customers.csv
python -m pytest -q
```

POST /customers accepts {"name":"Anna","city":"Brossard","amount":"120.50"}. GET /customers lists all records; ?city=Brossard optionally filters. GET, PUT and DELETE /customers/{customer_id} operate on one record. POST /ask accepts {"text":"Hello"}. GET /health checks availability. Importing twice creates duplicates; invalid rows reject the entire batch.

## Reading order and responsibilities
- app/models.py: database table; app/schemas.py: input/output validation.
- app/database.py: engine and session lifecycle. `yield` supplies a session to a route.
- app/repositories/customers.py: database queries and explicit writes. `select` builds a query; `scalars` executes it and returns model objects; `all` collects them. Empty city means no filter. `commit` saves, `refresh` reloads.
- app/routes/customers.py: HTTP endpoints and missing-record errors. Depends supplies a session.
- app/services/importer.py: CSV validation and one batch commit; scripts/import_customers.py is the command-line entry point.
- app/services/ai.py and app/routes/ai.py: mock or live Claude response.
- app/main.py: register routes and create local tables at startup. The small async lifespan function is framework setup, not asynchronous business logic.
- tests/test_main.py: pytest fixtures isolate database state and replace the database dependency.

## Optional Claude
Install requirements-ai.txt. Set AI_MODE=claude, ANTHROPIC_API_KEY and CLAUDE_MODEL in your shell. Use a valid model ID from your account. Never commit secrets. Live calls cost money and were not tested.

## Scope
SQLite is the tested default. PostgreSQL needs a driver and DATABASE_URL; not tested. No authentication, migrations or production deployment. Explicit assignments and commits are deliberate readability choices; repository commits are suitable for these single-operation endpoints, not multi-operation transactions. CSV uses a separate atomic batch. Keep previous project files and databases separate.
