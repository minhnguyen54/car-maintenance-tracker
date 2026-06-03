# Car Maintenance Intelligence Dashboard

An analytics-focused Django application for importing, filtering, visualizing, and querying vehicle maintenance history from CSV records.

## Overview

Car Maintenance Intelligence Dashboard helps vehicle owners track service history across one or more cars. The Django dashboard imports maintenance logs, stores records in PostgreSQL, filters data by vehicle/date/service type, renders cost and service charts, and optionally answers maintenance questions with the OpenAI API.

The repository also includes a standalone `main.py` script for generating static chart images from the sample CSV dataset. That script is useful for quick local analysis, while the Django app is the primary portfolio-ready application.

## Key Features

- CSV upload flow for maintenance log imports
- PostgreSQL-backed service record storage through Django models
- Dashboard filters for vehicle, service type, and service date range
- Chart visualizations for service frequency, cost by service, cost over time, and services per vehicle
- Optional OpenAI-powered maintenance assistant
- Sample `data/maintenance_log.csv` dataset for local testing
- Standalone Python analysis script for exporting static chart images

## Tech Stack

- Python 3
- Django 5.2
- PostgreSQL
- pandas
- matplotlib
- seaborn
- OpenAI Python SDK
- python-dotenv
- Bootstrap 5

## Requirements

- Python 3.10 or newer recommended
- PostgreSQL running locally or on an accessible host
- An OpenAI API key if you want to enable the AI assistant

## Setup

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a local environment file:

```bash
cp .env.example .env
```

4. Update `.env` with your local database credentials and optional OpenAI API key.

5. Create the PostgreSQL database named in `POSTGRES_DB`.

6. Apply database migrations:

```bash
python manage.py migrate
```

7. Start the development server:

```bash
python manage.py runserver
```

8. Open the dashboard:

```text
http://127.0.0.1:8000/dashboard/
```

## Environment Variables

Copy `.env.example` to `.env` and provide local values.

| Variable               | Purpose                                                                                                |
| ---------------------- | ------------------------------------------------------------------------------------------------------ |
| `DJANGO_SECRET_KEY`    | Secret key used by Django for cryptographic signing. Use a unique value outside local development.     |
| `DJANGO_DEBUG`         | Enables Django debug mode when set to `True`. Set to `False` for production-like deployments.          |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated list of hosts Django may serve.                                                        |
| `POSTGRES_DB`          | PostgreSQL database name.                                                                              |
| `POSTGRES_USER`        | PostgreSQL username.                                                                                   |
| `POSTGRES_PASSWORD`    | PostgreSQL password.                                                                                   |
| `POSTGRES_HOST`        | PostgreSQL host, commonly `localhost` for local development.                                           |
| `POSTGRES_PORT`        | PostgreSQL port, commonly `5432`.                                                                      |
| `OPENAI_API_KEY`       | Optional API key for the maintenance assistant. Leave blank to run the dashboard without AI responses. |

Never commit real `.env` files or production secrets.

## Data Import

The dashboard accepts CSV uploads with these columns:

```text
Date,Vehicle,Mileage,Service,Cost,Notes
```

The sample dataset at `data/maintenance_log.csv` follows this format.

## Standalone Chart Script

To generate static images from the sample CSV file:

```bash
python main.py
```

Generated chart images are written to `plots/`. These images are treated as local/generated artifacts and are ignored by Git.

## Project Structure

```text
.
|-- carMaintenanceTracker/      # Django project settings and root URL configuration
|-- maintenance/                # Dashboard app: models, forms, views, chart helpers, templates
|-- data/                       # Sample maintenance CSV data
|-- exports/                    # Existing generated chart exports; review before publishing
|-- plots/                      # Generated chart output from main.py
|-- main.py                     # Standalone CSV analysis and chart-generation script
|-- manage.py                   # Django management entry point
|-- requirements.txt            # Python dependency list
|-- .env.example                # Documented environment variable template
`-- README.md                   # Project documentation
```

## Future Improvements

- Add automated tests for CSV import, dashboard filters, and chart helper functions
- Add CSV validation with clear user-facing errors for missing or malformed columns
- Add pagination for large maintenance datasets
- Add authentication for multi-user maintenance logs
- Add Docker Compose for repeatable PostgreSQL setup
- Replace static AI prompts with context-aware answers based on the user's stored maintenance data
- Add deployment documentation for Render, Railway, Fly.io, or a similar platform

## Author

Minh Nguyen
