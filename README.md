# Production Shortage API

The Production Shortage API is designed to help manufacturing area leads track missing parts, material shortages, and affected work orders. Its purpose is to improve communication across production cells and help prevent delays in customer orders.

## Setup

Make sure Python 3.10 or higher and Git are installed before beginning. This project was developed using Python 3.14.

### 1. Clone the repository

```bash
git clone https://github.com/VictoriaPix3l/production-shortage-api.git
cd production-shortage-api
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

The virtual environment keeps the project's dependencies separate from other Python projects.

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file using the provided template.

```bash
cp .env.example .env
```

Generate a secure JWT secret using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Open the `.env` file and replace the JWT_SECRET placeholder with the generated value. See the Environment Variables section below for additional configuration details.

### 5. Run the application

Set the Flask application entry point and start the development server.

```bash
export FLASK_APP="app:create_app"
flask run --port 5001
```

The application will be available at:

http://127.0.0.1:5001

To verify that the application is running, open a separate terminal and run:

```bash
curl -i http://127.0.0.1:5001/health
```

The health endpoint should return HTTP 200 OK.

## Environment Variables

Before running the application, create a `.env` file in the project root using `.env.example` as a template.

The application uses the following environment variables:

- `APP_ENV`: Determines which application configuration to use. Set this to `development` for local development.
- `JWT_SECRET`: A long, randomly generated secret used for signing authentication tokens. Replace the example placeholder with your own secure value.
- `DATABASE_URL`: Specifies the database connection. For local development, use `sqlite:///dev.db`.

The `.env` file contains private configuration values and should never be committed to GitHub. The `.env.example` file provides safe example values for other developers.

## Database Migrations

This project uses Flask-Migrate to manage database schema changes. Migrations should be used when setting up the database for the first time or when changes are made to the database models.

Before running migrations, make sure the virtual environment is activated, the `.env` file is configured, and the Flask application is set correctly.

```bash
export FLASK_APP="app:create_app"
```

### 1. Initialize migrations

Run the following command once if the migrations directory does not already exist:

```bash
flask db init
```

### 2. Generate a migration

After creating or modifying database models, generate a migration with a descriptive message explaining the changes.

```bash
flask db migrate -m "Describe database changes"
```

Review the generated migration before applying it.

### 3. Apply migrations

Run the following command to apply pending migrations to the database:

```bash
flask db upgrade
```

Developers cloning the repository after migrations have been created only need to run `flask db upgrade` to apply the existing migrations.

The database connection is determined by the `DATABASE_URL` variable in the `.env` file. For local development, the project uses `sqlite:///dev.db`, which stores the SQLite database in the application's instance directory.

Migration files should be committed to GitHub so that other developers can reproduce the database structure. The local database file and private `.env` file should not be committed.
