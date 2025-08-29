# hospital_cli: Manage hospital records via CLI

A Python CLI app for managing hospital records using Click and SQLAlchemy (SQLite).


## Features
- Initialize database tables
- Add, list, and update patients (with allergies)
- Add, list, and update doctors (with specialty)
- Add, list, and update appointments (linking patients and doctors, with status, diagnosis, prescription, notes)
- Input validation for all creation commands
- Uses Alembic for migrations

pipenv run python -m hospital_cli.cli list-patients

## Usage

```sh
pipenv install
pipenv run python -m hospital_cli.cli init

# Patients
pipenv run python -m hospital_cli.cli add-patient "John Doe" "555-1234" --allergies "Peanuts"
pipenv run python -m hospital_cli.cli list-patients
pipenv run python -m hospital_cli.cli update-patient 1 --name "Jane Doe" --phone "555-5678" --allergies "None"

# Doctors
pipenv run python -m hospital_cli.cli add-doctor "Dr. Smith" --specialty "Cardiology"
pipenv run python -m hospital_cli.cli list-doctors

# Appointments
pipenv run python -m hospital_cli.cli add-appointment 1 1 "2025-09-01" --status approved --diagnosis "Checkup" --prescription "None" --notes "First visit"
pipenv run python -m hospital_cli.cli list-appointments
pipenv run python -m hospital_cli.cli update-appointment 1 --status cancelled --diagnosis "Routine" --prescription "Aspirin" --notes "Rescheduled"
```

## CLI Commands

- `init` — Initialize the database tables
- `add-patient <name> <phone> --allergies <allergies>` — Add a new patient
- `list-patients` — List all patients
- `update-patient <id> [--name <name>] [--phone <phone>] [--allergies <allergies>]` — Update patient info
- `add-doctor <name> [--specialty <specialty>]` — Add a new doctor
- `list-doctors` — List all doctors
- `add-appointment <patient_id> <doctor_id> <date> [--status <status>] [--diagnosis <diagnosis>] [--prescription <prescription>] [--notes <notes>]` — Add a new appointment
- `list-appointments` — List all appointments
- `update-appointment <id> [--status <status>] [--diagnosis <diagnosis>] [--prescription <prescription>] [--notes <notes>]` — Update appointment info

## Migrations

To create and apply migrations:

```sh
pipenv run alembic revision --autogenerate -m "describe changes"
pipenv run alembic upgrade head
```

## Project Structure

- hospital_cli/
    - __init__.py
    - cli.py
    - database.py
    - models.py
- Pipfile
- setup.py
- README.md
